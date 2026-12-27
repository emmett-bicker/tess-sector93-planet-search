#!/usr/bin/env python3
"""Compare every candidate with the public planet lists. Standard library only.

    python code/crossmatch_catalogs.py --download        # fetch today's lists, then compare
    python code/crossmatch_catalogs.py                   # compare with lists already in data/catalogs

Lists: NASA Exoplanet Archive (TOI table and confirmed planets), ExoFOP (TOI and community TOI), three published
TESS searches whose candidates are not all on ExoFOP (T16, RAVEN, Lastovka+ 2026), two informal catalogues
(eumemic/exoplanets on GitHub, Claybrook on Zenodo) and data/other_listings.csv, single finds from a web search.
T16 has to be fetched by hand, see data/README.md.

A row is a match when
  same_star      the TIC number is in the list
  same_position  a listed object lies within 4 arcsec (same star under another number)
  same_signal    a listed object within 150 arcsec has the same period, or a simple multiple of it
                 (the dip may belong to that neighbour)
"""
import argparse
import csv
import gzip
import json
import math
import sys
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "data" / "catalogs"
EUMEMIC = "https://raw.githubusercontent.com/eumemic/exoplanets/HEAD/"
CLAYBROOK = "https://zenodo.org/api/records/25648885/files/"
SIGNALS = ["all_signals", "all_signals_faint_t1", "all_signals_faint_t2", "all_signals_long",
           "all_signals_long_toi_hosts", "all_signals_tce", "all_signals_toi_hosts"]
URLS = {
    "nasa_toi.csv": "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+toi,tid,ra,dec,"
                    "pl_orbper,tfopwg_disp,toi_created+from+toi&format=csv",
    "nasa_pscomppars.csv": "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_name,tic_id,"
                           "ra,dec,pl_orbper,disc_year+from+pscomppars&format=csv",
    "exofop_toi.csv": "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv",
    "exofop_ctoi.csv": "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv",
    "raven_vet_table.csv": "https://zenodo.org/api/records/19661443/files/vet_table.csv/content",
    "raven_nsfp09_table.csv": "https://zenodo.org/api/records/19661443/files/nsfp09_table.csv/content",
    "lastovka_tce_table.txt": "https://zenodo.org/api/records/23504163/files/tce_table.txt/content",
    "eumemic_candidates.csv": EUMEMIC + "results_public/candidates_allsky.csv",
    "eumemic_classifier_table.csv.gz": EUMEMIC + "validation/false_alarm_classifier_table.csv.gz",
    **{f"eumemic_{s}.csv.gz": EUMEMIC + f"results_public/{s}.csv.gz" for s in SIGNALS},
    "claybrook_candidates.csv": CLAYBROOK + "planet_candidates.csv/content",
    "claybrook_removed.csv": CLAYBROOK + "removed_signals.csv/content",
}
# file, label, TIC column, ra column, dec column, period column, name column, disposition column
LISTS = [
    ("nasa_toi.csv", "NASA TOI", "tid", "ra", "dec", "pl_orbper", "toi", "tfopwg_disp"),
    ("nasa_pscomppars.csv", "NASA confirmed planet", "tic_id", "ra", "dec", "pl_orbper", "pl_name", None),
    ("exofop_toi.csv", "ExoFOP TOI", "TIC ID", "RA", "Dec", "Period (days)", "TOI", "TFOPWG Disposition"),
    ("exofop_ctoi.csv", "ExoFOP community TOI", "TIC ID", "RA", "Dec", "Period (days)", "CTOI", "User Disposition"),
    ("t16_candidates.csv", "T16 search (Roth+ 2026)", "TICID", "ra", "dec", "P_med", None, None),
    ("raven_vet_table.csv", "RAVEN vetted", "ticid", "ra", "dec", "bls_per", None, None),
    ("raven_nsfp09_table.csv", "RAVEN unvetted peaks", "ticid", "ra", "dec", "bls_per", None, None),
    ("lastovka_tce_table.txt", "faint-star search (Lastovka+ 2026)", "tic", "ra", "dec", "period", None, "disposition"),
    ("eumemic_candidates.csv", "eumemic candidates", "TIC", None, None, "P_d", None, "tier"),
    ("eumemic_classifier_table.csv.gz", "eumemic vetted detections", "tic", None, None, "period", None, "cls"),
    *[(f"eumemic_{s}.csv.gz", "eumemic raw detections", "tic", None, None, "period", None, None) for s in SIGNALS],
    ("claybrook_candidates.csv", "Claybrook 2026", "tic", "ra_deg", "dec_deg", "period_days", None, "tier"),
    ("claybrook_removed.csv", "Claybrook 2026, removed", "tic", "ra_deg", "dec_deg", "period_days", None, "removed_because"),
    ("other_listings.csv", "other", "tic_id", None, None, "period_days", "link", "status"),
]
RATIOS = (1.0, 2.0, 0.5, 3.0, 1 / 3.0, 1.5, 2 / 3.0)
# Same signal although the listed period differs. Lastovka+ print 11.0 d for TIC 30850170, but their
# transit time (BTJD 1329.8174) is only 0.2 h off this signal's 10.96057 d clock, 229 orbits earlier.
SAME_BY_HAND = {("30850170", "faint-star search (Lastovka+ 2026)")}


def num(text):
    try:
        value = float(str(text).strip())
        return value if math.isfinite(value) else None
    except ValueError:
        return None


def degrees(text, is_ra):
    value = num(text)
    if value is not None:
        return value
    text = str(text).strip()
    if text.count(":") != 2:
        return None
    a, b, c = text.split(":")
    sign = -1.0 if a.strip().startswith("-") else 1.0
    value = abs(float(a)) + float(b) / 60 + float(c) / 3600
    return sign * value * (15.0 if is_ra else 1.0)


def separation_arcsec(ra1, de1, ra2, de2):
    d1, d2 = math.radians(de1), math.radians(de2)
    s = (math.sin((d2 - d1) / 2) ** 2
         + math.cos(d1) * math.cos(d2) * math.sin(math.radians(ra2 - ra1) / 2) ** 2)
    return math.degrees(2 * math.asin(min(1.0, math.sqrt(s)))) * 3600


def period_ratio(p, q):
    """Simple ratio q/p if the two periods agree within 0.2 percent, else None."""
    if not p or not q:
        return None
    for r in RATIOS:
        if abs(q / p / r - 1) < 0.002:
            return round(r, 3)
    return None


def read_rows(path):
    """Rows of a CSV file, or of the Lastovka text table (TIC, magnitude, ra, dec, period, ..., disposition)."""
    with (gzip.open if path.suffix == ".gz" else open)(path, "rt", newline="", errors="replace") as fh:
        if path.suffix != ".txt":
            for row in csv.DictReader(fh):
                if row.get("label") != "inverted":  # eumemic also lists test signals from light curves turned upside down
                    yield row
            return
        for line in fh:
            w = line.split()
            if len(w) > 10 and w[0].isdigit() and w[-1] in ("PC", "FP", "NFP"):
                yield dict(tic=w[0], ra=w[2], dec=w[3], period=w[4], disposition=w[-1])


def load_lists():
    by_tic, grid, sizes = defaultdict(list), defaultdict(list), {}
    for fn, label, c_tic, c_ra, c_de, c_per, c_name, c_disp in LISTS:
        path = CAT / fn if fn != "other_listings.csv" else ROOT / "data" / fn
        if not path.exists():
            continue
        n = 0
        for row in read_rows(path):
            tic = "".join(ch for ch in str(row.get(c_tic) or "").split(".")[0] if ch.isdigit()).lstrip("0")
            ra, de = degrees(row.get(c_ra), True), degrees(row.get(c_de), False)
            entry = dict(list=row.get("list") or label, tic=tic, ra=ra, dec=de, period=num(row.get(c_per)),
                         name=(row.get(c_name) or "").strip() if c_name else "",
                         disposition=(row.get(c_disp) or "").strip() if c_disp else "")
            n += 1
            if tic:
                by_tic[tic].append(entry)
            if ra is not None and de is not None:
                grid[(int(ra // 1), int((de + 90) // 1))].append(entry)
        sizes[label] = sizes.get(label, 0) + n
    return by_tic, grid, sizes


def near(grid, ra, de, radius=150.0):
    span = radius / 3600.0 / max(0.05, math.cos(math.radians(de)))
    cells = {(int((ra + dx) % 360 // 1), int((de + 90 + dy) // 1))
             for dx in (-span, 0, span) for dy in (-radius / 3600.0, 0, radius / 3600.0)}
    for cell in cells:
        for e in grid.get(cell, ()):
            sep = separation_arcsec(ra, de, e["ra"], e["dec"])
            if sep <= radius:
                yield sep, e


def compare(tic, period, ra, de, by_tic, grid):
    hits = []
    for e in by_tic.get(str(tic).lstrip("0"), ()):
        ratio = 1.0 if (e["tic"], e["list"]) in SAME_BY_HAND else period_ratio(period, e["period"])
        hits.append(dict(kind="same_star", list=e["list"], name=e["name"], disposition=e["disposition"],
                         period=e["period"], ratio=ratio, sep=0.0))
    if ra is not None and de is not None:
        for sep, e in near(grid, ra, de):
            if e["tic"] == str(tic).lstrip("0"):
                continue
            ratio = period_ratio(period, e["period"])
            if sep <= 4.0 or ratio is not None:
                hits.append(dict(kind="same_position" if sep <= 4.0 else "same_signal", list=e["list"],
                                 name=e["name"], disposition=e["disposition"], period=e["period"],
                                 ratio=ratio, sep=round(sep, 1), other_tic=e["tic"]))
    return hits


def fetch(fn):
    req = urllib.request.Request(URLS[fn], headers={"User-Agent": "planet-list-check/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r:
        (CAT / fn).write_bytes(r.read())
    print("fetched", fn, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--download", action="store_true", help="fetch today's lists first")
    ap.add_argument("--candidates", type=Path, default=ROOT / "findings" / "candidates.jsonl")
    ap.add_argument("--out", type=Path, default=ROOT / "findings" / "crossmatch.json")
    a = ap.parse_args()
    CAT.mkdir(parents=True, exist_ok=True)
    if a.download:
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(fetch, URLS))
    by_tic, grid, sizes = load_lists()
    if not sizes:
        sys.exit("no lists in data/catalogs: run with --download, and see data/README.md for T16 and RAVEN")
    rows = [json.loads(x) for x in a.candidates.read_text().splitlines() if x.strip()]
    out = []
    for r in rows:
        out.append(dict(tic_id=int(r["tic_id"]), period_days=float(r["period_days"]),
                        hits=compare(r["tic_id"], float(r["period_days"]), num(r.get("ra_deg")),
                                     num(r.get("dec_deg")), by_tic, grid)))
    if not (CAT / "t16_candidates.csv").exists() and a.out.name == "crossmatch.json":
        a.out = a.out.with_name("crossmatch_without_t16.json")
        print("T16 table missing (see data/README.md): ten known matches cannot show up.\n"
              "The full result in findings/crossmatch.json is left as it is; this run goes to", a.out.name)
    a.out.write_text(json.dumps(dict(lists=sizes, n=len(out), results=out), indent=1))
    print("lists:", sizes)
    print("candidates:", len(out), "| with any match:", sum(bool(o["hits"]) for o in out))
    for o in out:
        for h in o["hits"]:
            print(o["tic_id"], round(o["period_days"], 5), h)


if __name__ == "__main__":
    main()
