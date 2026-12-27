#!/usr/bin/env python3
"""Join the result files into one table with one label per signal. Standard library only.

    python code/build_findings.py        # writes findings/candidates.csv, candidates.jsonl, earlier_signals.csv

Labels, first rule that fits:
  false_alarm      a published search calls the same signal a false positive, or it failed a test here
  already_listed   the same signal, at this star or a neighbour within 150 arcsec, is in someone else's public list,
                   as a candidate or as an unvetted detection; a signal that failed a test here only moves from
                   false_alarm to this label if the other list calls it a candidate
  disputed         TIC 38515255: one automatic test rejected it, two later AI audits kept it, unconfirmed
  new_candidate    passed the session's tests, on no list that was checked, and a second, simpler measurement
                   agrees: S/N 7 or more, and the blind search finds the same clock by itself
  new_weaker       passed the session's tests, on no list that was checked, but the second measurement is
                   weaker than that
  partly_checked   passed the light-curve and noise tests; the position test gave no result
  unclear          a test raised a doubt that nobody resolved, or only the unreliable pixel test rejected the signal
  not_checked      found in the second swarm run; never vetted
No label means "planet": nothing here is confirmed by an independent telescope, and no signal is free of doubt.
data/agent_doubts.csv holds, in short words, what the agent that found a signal wrote about its weak points
(field "notes" in results/swarm/BEST_PLANETS_final.jsonl).
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
# The first pixel tests took the brightest spot of a small image, which was often noise or stray light.
PIXEL = "rejected only by the pixel test {}, which is unreliable (CONTEXT.md, section 4)"
WORDS = {
    "CONFIRMED_OFF_TARGET": "the pixel test of round 1 puts the light loss elsewhere, but it is unreliable",
    "APERTURE_GROWTH": "the dip grows with the aperture, so a neighbour causes it",
    "ECCENTRIC_SECONDARY": "a second dip elsewhere in the orbit: eclipsing pair of stars",
    "HALF_PHASE_SECONDARY": "a second dip half an orbit later: eclipsing pair of stars",
    "ODD_EVEN": "odd and even dips differ: eclipsing pair of stars",
    "ELLIPSOIDAL": "the star is distorted like a close pair of stars",
    "WEAK_OR_NO": "no clear dip when all sectors are combined",
    "FAILS_PERMUTATION": "randomly shuffled data give dips as strong",
    "SINGLE_EVENT": "rests on a single event",
    "INCONSISTENT_SECTORS": "the dip is missing in many sectors",
    "FAILS_LEAVE_ONE": "disappears when one sector is left out",
    "FAILS_REDNOISE": "slow noise gives dips as strong",
    "SKY_STACK_OFF": "the light is lost next to this star",
    "OFF_TARGET_SKY": "the light is lost next to this star",
    "NEIGHBOR_AT_PEAK": "a neighbouring star sits where the light is lost",
    "ABOVE_MS": "the star is brighter than a single star of its colour: possible binary",
    "HIGH_RUWE": "Gaia sees the star wobble: possible binary",
    "CLOSE_NEIGHBOR": "a close neighbour could cause the dip",
    "GRAZING": "the dip is V-shaped, as in a grazing pair of stars",
    "MARGINAL_HALF": "a faint second dip half an orbit later",
    "HIGH_GAIA_RVERR": "Gaia sees the star's velocity change",
    "SKY_STACK_WEAK": "the dip is weak at the star's own position",
    "MARGINAL_REDNOISE": "close to the noise limit",
}


SAME = {"same"} | {f"1/{n} of it" for n in range(2, 11)}


def lines(path):
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def index(rows):
    """Look-up by star and period; the files round periods differently."""
    table = {}
    for r in rows:
        table.setdefault(int(r["tic_id"]), []).append(r)
    return lambda tic, p: next((r for r in table.get(tic, ()) if abs(r["period_days"] / p - 1) < 2e-3), {})


def first(row, *keys):
    return next((row[k] for k in keys if isinstance(row.get(k), (int, float))), None)


def plain(codes):
    out = []
    for c in codes:
        text = next((w for k, w in WORDS.items() if c.startswith(k)), None)
        if text and text not in out:
            out.append(text)
    return "; ".join(out)


def same_clock(found, listed, others):
    """How the blind search's best period relates to the listed one."""
    def simple(p):
        for n in range(1, 11):
            if abs(found * n / p - 1) < 1e-3:
                return "same" if n == 1 else f"1/{n} of it"
        return next((f"{a}/{b} of it" for a, b in ((2, 1), (3, 1), (2, 3), (3, 2)) if abs(found / p * b / a - 1) < 1e-3), None)
    if simple(listed):
        return simple(listed)
    hit = next((p for p in others if simple(p)), None)
    return f"finds this star's other listed signal ({hit:.3f} d)" if hit else f"other period stronger ({found:.4f} d)"


# Tables of detections that their own authors did not call candidates.
RAW = {"RAVEN unvetted peaks": "", "eumemic raw detections": "", "Nguyen 2026 graded detections": ", but not one of its candidates",
       "eumemic vetted detections": ", but not one of its candidates"}


def rejected(h):
    d = h["disposition"]
    return d in ("FP", "NFP") or d.startswith("likely") or h["list"].endswith("removed")


def from_lists(same):
    """Label and wording for a signal that is already in public lists."""
    best = {}
    for h in sorted(same, key=lambda h: (not rejected(h), h["list"] in RAW, h["sep"])):
        best.setdefault(h["list"], h)
    if "eumemic candidates" in best:  # its candidates are in its signal tables too
        best = {k: h for k, h in best.items() if k not in RAW or not k.startswith("eumemic")}
    parts = []
    for name, h in list(best.items())[:3]:
        where = "this star" if h["kind"] == "same_star" else f"neighbour TIC {h['other_tic']}, {h['sep']} arcsec away"
        d, note = h["disposition"], RAW.get(name, "")
        if rejected(h):
            note = f", dropped there: {d.lower()}" if name.endswith("removed") else ", called a false positive there"
        elif name == "eumemic vetted detections" and d == "offset":
            note = ", but not one of its candidates: its best image puts the light loss over 15 arcsec from the star"
        elif d and name not in RAW and d != "PC":
            note = f", {d if d.startswith('Tier') or len(d) > 2 else 'tier ' + d}"
        parts.append(f"in {name} at {h['period']:.4f} d ({where}{note})")
    label = "false_alarm" if any(rejected(h) for h in same) else "already_listed"
    return label, "; ".join(parts)


def earlier():
    """Signals found before the overnight swarm (evening of 16 Dec), plus one from a separate session."""
    match = index(json.loads((ROOT / "findings/crossmatch_earlier.json").read_text())["results"])
    pairs = index(json.loads((ROOT / "findings/variable_stars_earlier.json").read_text())["same_period"])
    rows = []
    for r in json.loads((RES / "sweep_16dec/s93_all_unlisted_bulletproof.json").read_text())["results"]:
        v, g = r["verdict"], r.get("gaia") or {}
        if v == "REJECT_OFF_TARGET":
            label, why = "unclear", PIXEL.format("of 16 December")
        elif v.startswith("REJECT"):
            label, why = "false_alarm", "failed the light-curve tests of the 16 December sweep"
        else:
            label, why = "partly_checked", "passed the 16 December sweep, not part of the later rounds"
            if (g.get("ruwe") or 0) > 1.4:
                why += f"; Gaia sees the star wobble (RUWE {g['ruwe']}): possible binary"
        rows.append(dict(tic_id=r["tic_id"], period_days=r["period_days"], label=label, reason=why, session_verdict=v,
                         depth_ppm=r.get("depth_ppm"), radius_earth=r.get("rp_rearth"), snr_listed=r.get("snr_stack"),
                         epoch_btjd=round(r["epoch_bjd_tdb"] - 2457000, 5) if r.get("epoch_bjd_tdb") else None,
                         duration_hours=r.get("dur_hr"), ra_deg=r["ra"], dec_deg=r["dec"], found_by=r["who"].split("(")[0],
                         source="results/sweep_16dec/s93_all_unlisted_bulletproof.json"))
    rows += json.loads((RES / "sweep_16dec/single_signals.json").read_text())
    for r in rows:
        same = [h for h in match(r["tic_id"], r["period_days"]).get("hits", []) if h["ratio"]]
        pair = pairs(r["tic_id"], r["period_days"])
        if pair:
            r["label"], r["reason"] = "false_alarm", f"known eclipsing pair of stars in {pair['list']}; {r['reason']}"
        elif [h for h in same if h["list"] not in RAW] or (same and r["label"] != "false_alarm"):
            label, listed = from_lists(same)
            r["label"], r["reason"] = label, f"{listed}; {r['reason']}"
    order = ["new_candidate", "partly_checked", "unclear", "already_listed", "false_alarm"]
    rows.sort(key=lambda r: (order.index(r["label"]), r["tic_id"]))
    with (ROOT / "findings/earlier_signals.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, rows[0], extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "earlier signals:", dict(Counter(r["label"] for r in rows)))


def main():
    signals = lines(RES / "swarm" / "BEST_PLANETS_final.jsonl")
    verdict = index(json.loads((RES / "vetting/courtroom_master_verdicts.json").read_text())["targets"])
    round1 = index(json.loads((RES / "vetting/killer_vet_calibrated.json").read_text())["results"])
    round2 = index(json.loads((RES / "vetting/level2_redteam_report.json").read_text())["results"])
    fold = index(lines(RES / "recheck_26dec/fold.jsonl"))
    blind = index(lines(RES / "recheck_26dec/blind_search.jsonl"))
    doubts = index([dict(r, period_days=float(r["period_days"]))
                    for r in csv.DictReader((ROOT / "data/agent_doubts.csv").open(newline=""))])
    planted = index([r for r in lines(RES / "recheck_26dec/planted.jsonl") if "error" not in r])
    match = index(json.loads((ROOT / "findings/crossmatch.json").read_text())["results"])
    periods = {}
    for s in signals:
        periods.setdefault(s["tic_id"], []).append(s["period_days"])

    rows = []
    for s in signals:
        tic, p = s["tic_id"], s["period_days"]
        v, r1, r2, f, b = verdict(tic, p), round1(tic, p), round2(tic, p), fold(tic, p), blind(tic, p)
        hits = match(tic, p).get("hits", [])
        same = [h for h in hits if h["ratio"]]
        name = v.get("verdict", "")
        codes = list(r1.get("kills", [])) + list(r2.get("l2_kills", [])) + list(v.get("caveats", []))
        pixel_only = name.startswith("KILLED") and codes and all(c.startswith("CONFIRMED_OFF_TARGET") for c in codes)
        killed = name.startswith("KILLED") and not pixel_only
        if name in ("SUSPECT_L1", "FRAGILE_L2", "DEMOTED_WEAK_PIXELS"):
            codes += list(r1.get("flags", [])) + list(r2.get("l2_warnings", []))
        why = PIXEL.format("of round 1") if pixel_only else plain(codes)
        found = same_clock(b["blind_period"], p, [q for q in periods[tic] if q != p]) if "blind_period" in b else "not run"
        candidate_lists = [h for h in same if h["list"] not in RAW]
        if tic != 38515255 and (candidate_lists or (same and not killed)):
            label, listed = from_lists(same)
            why = listed + (f"; also {why}" if why else "")
        elif tic == 38515255:
            label = "disputed"
            why = ("weak in the second measurement (S/N 5.5) and not found by the blind search; the automatic pixel "
                   "test put the light loss beside the star, a later pixel analysis on it; one AI audit says credible "
                   "but unvalidated, would not announce a discovery, the other says likely real but not confirmed")
        elif killed:
            label = "false_alarm"
        elif pixel_only:
            label = "unclear"
        elif name.startswith(("TIER0", "TIER1")):
            agrees = first(f, "snr") and f["snr"] >= 7 and found in SAME
            label = "new_candidate" if agrees else "new_weaker"
            why = why or "passed every test of the session"
        elif name.startswith("TIER2"):
            label = "partly_checked"
            why = "position on the pixel images not measured" + (f"; {why}" if why else "")
        elif name:
            label = "unclear"
            why = why or "borderline values in the first round"
        else:
            label, why = "not_checked", "second swarm run, never vetted"
        doubt = doubts(tic, p).get("doubt")
        if doubt:
            why += "; doubt noted by the agent that found it: " + doubt
        codes += [c for c in list(r1.get("flags", [])) + list(r2.get("l2_warnings", [])) if c not in codes]
        rows.append(dict(
            tic_id=tic, period_days=p, label=label, reason=why, session_verdict=name or "none",
            depth_ppm=s["depth_ppm"], radius_earth=first(v, "rp_rearth") or first(
                s, "radius_earth", "rp_rearth", "radius_earth_proxy", "planet_radius_earth", "rp_earth_approx",
                "radius_earth_estimate", "limb_darkened_circular_rp_rearth", "radius_earth_circular_fit",
                "radius_circular_fit_earth"),
            light_vs_earth=first(v, "insol_earth") or first(
                s, "insolation_earth", "insolation_earth_proxy", "insolation_earth_estimate", "insolation_earth_approx"),
            distance_ly=first(v, "dist_ly"), snr_listed=s["snr"],
            recheck_snr=first(f, "snr"), recheck_expected_snr=first(planted(tic, p), "planted_snr"),
            recheck_depth_ppm=first(f, "depth_ppm"), recheck_events=f.get("events"),
            recheck_shifts_as_deep=f.get("shifts_as_deep"),
            blind_search=found,
            epoch_btjd=s["epoch_btjd"], duration_hours=s["duration_hours"], ra_deg=s["ra_deg"], dec_deg=s["dec_deg"],
            other_listed_periods="; ".join(f"{h['list']} {h['period']:.4f} d" for h in hits if not h["ratio"] and h["period"]),
            swarm_run=2 if s.get("wave") == 2 or str(s.get("wave")) == "2" else 1, agent=s["agent"],
            session_codes="; ".join(re.sub(r"\s+", " ", c) for c in codes),
            source="results/swarm/BEST_PLANETS_final.jsonl" + (" + results/vetting/" if name else "")))
    order = ["new_candidate", "new_weaker", "disputed", "partly_checked", "unclear", "not_checked", "already_listed",
             "false_alarm"]
    rows.sort(key=lambda r: (order.index(r["label"]), -(r["recheck_snr"] or 0)))
    tidy = lambda x: "" if x is None else (f"{x:.6g}" if isinstance(x, float) and abs(x) < 1e5 else x)
    exact = ("period_days", "epoch_btjd", "ra_deg", "dec_deg")
    with (ROOT / "findings/candidates.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, rows[0])
        w.writeheader()
        for r in rows:
            w.writerow({k: (x if k in exact else tidy(x)) for k, x in r.items()})
    with (ROOT / "findings/candidates.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    print(len(rows), "signals on", len({r["tic_id"] for r in rows}), "stars")
    for k in order:
        part = [r for r in rows if r["label"] == k]
        print(f"  {k:15s} {len(part):4d} signals on {len({r['tic_id'] for r in part}):4d} stars")
    earlier()


if __name__ == "__main__":
    main()
