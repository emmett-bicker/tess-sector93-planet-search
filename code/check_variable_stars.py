#!/usr/bin/env python3
"""Look for known variable stars, eclipsing pairs and three older planet searches at the signals' positions.

    python code/check_variable_stars.py            # about a minute, needs the internet

A signal is reported when a listed object within 60 arcsec has the same period or a simple multiple of it.
Sources: VSX, Gaia DR3 eclipsing binaries, TESS eclipsing binaries (Prsa+ 2022), and the searches DTARPS
(Melton+ 2024), DIAMANTE (Montalto+ 2020) and Olmschenk+ 2021. All come from the VizieR mirror at Harvard;
the main server in Strasbourg was down when this was written.
"""
import argparse
import json
import math
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
SOURCES = {                                            # table, period column, name column
    "VSX": ("B/vsx/vsx", "Period", "Name"),
    "Gaia DR3 eclipsing binaries": ("I/358/veb", "Freq", "Source"),
    "TESS eclipsing binaries (Prsa+ 2022)": ("J/ApJS/258/16/tess-ebs", "Per", "TIC"),
    "DTARPS (Melton+ 2024)": ("J/AJ/167/203", "Period", "TIC"),
    "DIAMANTE (Montalto+ 2020)": ("J/MNRAS/498/1726", "p", "TIC"),
    "Olmschenk+ 2021": ("J/AJ/161/273", "Per", "TIC"),
}
RATIOS = (1, 2, 1 / 2, 3, 1 / 3, 4, 1 / 4)


def ask(table, positions):
    listing = "\n".join(f"{ra:.6f} {de:+.6f}" for ra, de in positions)
    body = f"-source={table}\n-c.rs=60\n-out.max=20000\n-out.add=_r\n-out.all\n-c=<<====L\n{listing}\n====L\n"
    req = urllib.request.Request(SERVER, data=body.encode(), headers={"Content-Type": "text/plain"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read().decode("utf-8", "replace")


def parse(text, positions):
    """Yield (index of the position asked for, row)."""
    here, cols = None, None
    for line in text.splitlines():
        m = re.match(r"#Constraint\s+(\S+?)\s*([+-]\S+)", line)
        if m:
            ra, de = float(m[1]), float(m[2])
            here = min(range(len(positions)), key=lambda i: math.hypot(
                (positions[i][0] - ra) * math.cos(math.radians(de)), positions[i][1] - de))
            cols = None
        elif line.startswith("#") or not line.strip():
            continue
        else:
            f = [x.strip() for x in line.split("\t")]
            if "_r" in f:
                cols = f
            elif cols and len(f) == len(cols) and re.match(r"\d", f[cols.index("_r")]):
                yield here, dict(zip(cols, f))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--candidates", type=Path, default=ROOT / "findings/candidates.jsonl")
    ap.add_argument("--out", type=Path, default=ROOT / "findings/variable_stars.json")
    a = ap.parse_args()
    rows = [json.loads(x) for x in a.candidates.read_text().splitlines() if x.strip()]
    positions = sorted({(r["ra_deg"], r["dec_deg"]) for r in rows})
    with ThreadPoolExecutor(3) as pool:
        answers = dict(zip(SOURCES, pool.map(lambda k: ask(SOURCES[k][0], positions), SOURCES)))
    hits, sizes = [], {}
    for name, (table, c_per, c_name) in SOURCES.items():
        asked = answers[name].count("#Constraint")
        if asked < len(positions):
            raise SystemExit(f"{name}: the server answered for {asked} of {len(positions)} positions, try again")
        sizes[name] = 0
        for i, row in parse(answers[name], positions):
            sizes[name] += 1
            try:
                value = float(row[c_per])
            except (KeyError, ValueError):
                continue
            period = 1 / value if c_per == "Freq" else value
            for r in rows:
                if (r["ra_deg"], r["dec_deg"]) != positions[i]:
                    continue
                k = next((k for k in RATIOS if abs(period / r["period_days"] / k - 1) < 5e-4), None)
                if k:
                    hits.append(dict(tic_id=r["tic_id"], period_days=r["period_days"], list=name, name=row.get(c_name, ""),
                                     type=row.get("Type", ""), listed_period=period, ratio=round(k, 3), sep=float(row["_r"])))
    a.out.write_text(json.dumps(dict(positions=len(positions), objects_within_60_arcsec=sizes, same_period=hits), indent=1))
    print("positions:", len(positions), "| objects within 60 arcsec:", sizes)
    print("same period:", len(hits))
    for h in hits:
        print(" ", h)


if __name__ == "__main__":
    main()
