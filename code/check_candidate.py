#!/usr/bin/env python3
"""Re-measure one candidate from its public TESS light curve. Needs numpy only.

    python code/check_candidate.py                      # smallest example: TIC 271725587
    python code/check_candidate.py 38515255 --period 142.79074 --epoch 3911.6084 --duration 7.4
    python code/check_candidate.py --all --no-search    # every signal whose light curve is stored

Two independent questions are answered:
  1. fold    Is there a dip at the listed period? Depth, signal-to-noise, odd/even and half-phase test,
             and how often a random shift of the clock gives an equally strong dip.
  2. search  Without being told the period, which period between --min and --max is strongest?
A dip that repeats is a candidate, not a planet: a faint eclipsing pair can look the same.
"""
import argparse
import json
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
LC = ROOT / "data" / "lightcurves"
LIST = ROOT / "findings" / "candidates.jsonl"
STEP = 10.0 / 1440.0                                   # light curves are in 10-minute bins


def load(folder, tic):
    z = np.load(folder / f"{tic}.npz")
    t, f, s = z["time"], z["flux"].astype(float), z["sector"]
    order = np.argsort(t)
    return t[order], f[order], s[order]


def flatten(t, f, window):
    """Divide out slow brightness changes with a running median, segment by segment."""
    out = np.full(f.size, np.nan)
    edges = np.concatenate([[0], np.where(np.diff(t) > 0.5)[0] + 1, [t.size]])
    half = max(3, int(round(window / STEP / 2)))
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 2 * half:
            continue
        padded = np.pad(f[a:b], half, mode="reflect")
        trend = np.median(np.lib.stride_tricks.sliding_window_view(padded, 2 * half + 1), axis=1)
        out[a:b] = f[a:b] / trend
    good = np.isfinite(out)
    scatter = 1.4826 * np.median(np.abs(out[good] - 1))
    good &= (out - 1 < 4 * scatter) & (out > 0.5)     # drop upward spikes only
    return good, out


def weights(y, s):
    """Inverse variance per sector, from the point-to-point scatter."""
    w = np.zeros(y.size)
    for k in np.unique(s):
        m = s == k
        sig = 1.4826 * np.median(np.abs(y[m] - np.median(y[m])))
        w[m] = 1 / max(sig, 1e-5) ** 2
    return w


def box(t, y, w, period, epoch, duration, extra=None):
    """Weighted depth inside the box, its white-noise error, and the number of events with data."""
    x = (t - epoch + period / 2) % period - period / 2
    m = np.abs(x) < duration / 2
    if extra is not None:
        m &= extra
    if w[m].sum() == 0:
        return 0.0, np.inf, 0
    depth = -np.sum(w[m] * y[m]) / w[m].sum()
    return depth, 1 / math.sqrt(w[m].sum()), np.unique(np.round((t[m] - epoch) / period)).size


def profile(t, w, wy, freq, epoch, nb):
    """Sums of weight and weight*flux in nb phase bins; bin 0 starts at the given epoch."""
    phase = (t - epoch) * freq
    k = np.minimum(((phase - np.floor(phase)) * nb).astype(np.int64), nb - 1)
    return np.bincount(k, w, nb), np.bincount(k, wy, nb)


def boxes(a, width):
    """Circular running sum of `width` neighbouring bins."""
    c = np.concatenate([[0.0], np.cumsum(np.concatenate([a, a[:width - 1]]))])
    return c[width:] - c[:-width]


def fold(t, y, w, period, epoch, duration, trials=1000):
    """Measure the dip at a given clock, and compare it with the same clock shifted at random."""
    depth, err, events = box(t, y, w, period, epoch, duration)
    n = np.round((t - epoch) / period)
    odd, eo, _ = box(t, y, w, period, epoch, duration, n % 2 == 1)
    even, ee, _ = box(t, y, w, period, epoch, duration, n % 2 == 0)
    half, eh, _ = box(t, y, w, period, epoch + period / 2, duration)
    sw, sy = profile(t, w, w * y, 1 / period, epoch, max(20, int(round(10 * period / duration))))
    nb = sw.size
    width = max(1, int(round(duration / period * nb)))
    bw, by = boxes(sw, width), boxes(sy, width)
    lo, hi = width, nb - 2 * width                     # start bins that stay clear of the dip itself
    starts = np.random.default_rng(1).integers(lo, max(hi, lo + 1), trials)
    ok = bw[starts] > 0.2 * np.median(bw)
    null = -by[starts][ok] / bw[starts][ok]
    red = max(err, 1.4826 * np.median(np.abs(null - np.median(null))))   # includes slow noise
    # the same again without the single event that contributes most
    m = np.abs((t - epoch + period / 2) % period - period / 2) < duration / 2
    k = (n[m] - n[m].min()).astype(np.int64)
    ew, ey = np.bincount(k, w[m]), np.bincount(k, -w[m] * y[m])
    j = int(np.argmax(ey))
    rest = ew.sum() - ew[j]
    without = (ey.sum() - ey[j]) / rest if rest > 0 else 0.0
    scale = err / red
    return dict(depth_ppm=depth * 1e6, snr=depth / red, events=int(events),
                snr_without_best_event=without * math.sqrt(rest) * scale if rest > 0 else 0.0,
                odd_even_sigma=abs(odd - even) / math.hypot(eo, ee) * scale if math.isfinite(eo + ee) else None,
                half_phase_sigma=half / eh * scale if math.isfinite(eh) else None,
                shifts_as_deep=int(np.sum(null >= depth)), shifts=int(null.size))


def coarser(t, y, w, step):
    """Average neighbouring points into wider bins, to make the period search quick."""
    k = np.floor((t - t.min()) / step).astype(np.int64)
    sw = np.bincount(k, w)
    keep = sw > 0
    return np.bincount(k, w * t)[keep] / sw[keep], np.bincount(k, w * y)[keep] / sw[keep], sw[keep]


def scan(t, w, wy, t0, freqs, duration, per_transit):
    """Strongest box at each trial frequency: score and start phase."""
    score, start = np.empty(freqs.size), np.empty(freqs.size)
    for i, f in enumerate(freqs):
        nb = max(2 * per_transit, int(round(per_transit / f / duration)))
        sw, sy = profile(t, w, wy, f, t0, nb)
        bw, by = boxes(sw, per_transit), boxes(sy, per_transit)
        z = np.where(bw > 0, -by / np.sqrt(np.where(bw > 0, bw, 1)), 0)
        j = int(np.argmax(z))
        score[i], start[i] = z[j], j / nb
    return score, start


def search(t, y, w, duration, pmin, pmax, peaks=30):
    """Box search over all periods and phases: a coarse scan, then a fine one around the best peaks.

    Trial periods are spaced so that neighbours slip by one transit duration over the whole data set.
    SDE says how far the winner stands above the scores of similar periods, in units of their scatter.
    """
    ct, cy, cw = coarser(t, y, w, duration / 2)
    t0, span = ct.min(), ct.max() - ct.min()
    n = int(math.log(pmax / pmin) * span / duration) + 2
    freqs = np.geomspace(1 / pmax, 1 / pmin, n)
    score, _ = scan(ct, cw, cw * cy, t0, freqs, duration, 2)
    blocks = np.array_split(np.arange(n), min(60, max(1, n // 200)))
    centre = [b.mean() for b in blocks]
    level = np.interp(np.arange(n), centre, [np.median(score[b]) for b in blocks])
    noise = np.interp(np.arange(n), centre,
                      [1.4826 * np.median(np.abs(score[b] - np.median(score[b]))) for b in blocks])
    left, best = (score - level) / noise, None
    for _ in range(peaks):
        i = int(np.argmax(left))
        if not np.isfinite(left[i]):
            break
        left[max(0, i - 5):i + 6] = -np.inf
        fine = freqs[i] * (1 + np.linspace(-1, 1, 17) * duration / span)
        z, start = scan(t, w, w * y, t0, fine, duration, 6)
        j = int(np.argmax(z))
        epoch = t0 + (start[j] + duration * fine[j] / 2) / fine[j]
        sde = (z[j] - level[i]) / noise[i]
        if (best is None or sde > best["sde"]) and box(t, y, w, 1 / fine[j], epoch, duration)[2] >= 3:
            best = dict(period=1 / fine[j], epoch=epoch, sde=sde)
    if best is None:
        raise SystemExit("no period with at least three events in this range")
    return dict(best, periods_tried=n)


def relation(found, listed, tolerance):
    for a, b in ((1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)):
        if abs(found / listed * b / a - 1) < tolerance:
            return "the listed period" if a == b else f"{a}/{b} of the listed period"
    return "a different period"


def prepare(folder, tic, duration):
    t, f, s = load(folder, tic)
    good, flat = flatten(t, f, max(0.8, 4 * duration))
    t, y, s = t[good], flat[good] - 1, s[good]
    return t, y, weights(y, s), np.unique(s).size


def read_list(path):
    if not path.exists():
        return []
    rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
    return [dict(tic=int(r["tic_id"]), period=float(r["period_days"]), epoch=float(r["epoch_btjd"]),
                 duration_h=float(r["duration_hours"])) for r in rows if r.get("epoch_btjd") and r.get("duration_hours")]


def measure(folder, tic, period, epoch, duration_h, pmin, pmax, do_search):
    """Fold test and, if asked, blind search. The search range always reaches from P/2 to 2P."""
    d = duration_h / 24
    t, y, w, nsec = prepare(folder, tic, d)
    r = dict(tic_id=tic, period_days=period, epoch_btjd=epoch, duration_hours=duration_h, sectors=int(nsec),
             points=int(t.size), first_btjd=float(t.min()), last_btjd=float(t.max()))
    r.update(fold(t, y, w, period, epoch, d))
    if do_search:
        pmin, pmax = min(pmin, period / 2), max(pmax, period * 2)
        b = search(t, y, w, d, pmin, pmax)
        r.update(blind_period=b["period"], blind_sde=b["sde"], blind_from=pmin, blind_to=pmax,
                 periods_tried=b["periods_tried"],
                 blind_match=relation(b["period"], period, max(0.001, d / (t.max() - t.min()))))
    return r


def _job(args):
    try:
        return measure(*args)
    except Exception as e:                             # one bad star must not stop the others
        return dict(tic_id=args[1], period_days=args[2], error=f"{type(e).__name__}: {e}")


def show(r):
    num = lambda v: "n/a" if v is None else f"{v:.1f}"
    print(f"TIC {r['tic_id']}: {r['sectors']} sectors, {r['points']} points, "
          f"BTJD {r['first_btjd']:.0f} to {r['last_btjd']:.0f}")
    print(f"  listed   period {r['period_days']:.5f} d, epoch {r['epoch_btjd']:.4f}, duration {r['duration_hours']:.2f} h")
    print(f"  fold     depth {r['depth_ppm']:.0f} ppm, S/N {r['snr']:.1f} over {r['events']} events "
          f"({r['snr_without_best_event']:.1f} without the strongest one)")
    print(f"           {r['shifts_as_deep']} of {r['shifts']} random clock shifts are as deep")
    print(f"           odd/even difference {num(r['odd_even_sigma'])} sigma, "
          f"half-phase dip {num(r['half_phase_sigma'])} sigma (both should be small)")
    if "blind_period" in r:
        print(f"  search   {r['periods_tried']} periods from {r['blind_from']:.2f} to {r['blind_to']:.1f} d, listed period "
              f"not given:\n           strongest is {r['blind_period']:.5f} d (SDE {r['blind_sde']:.1f}) = {r['blind_match']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tic", type=int, nargs="?", default=271725587)
    ap.add_argument("--period", type=float, help="days")
    ap.add_argument("--epoch", type=float, help="mid-transit time in BTJD (BJD - 2457000)")
    ap.add_argument("--duration", type=float, help="hours")
    ap.add_argument("--min", type=float, default=1.0, help="shortest period of the blind search, days")
    ap.add_argument("--max", type=float, default=20.0, help="longest period of the blind search, days")
    ap.add_argument("--no-search", action="store_true", help="fold test only")
    ap.add_argument("--all", action="store_true", help="every listed signal that has a stored light curve")
    ap.add_argument("--jobs", type=int, default=4, help="with --all: stars worked on at the same time")
    ap.add_argument("--json", action="store_true", help="print one JSON object per signal")
    ap.add_argument("--lightcurves", type=Path, default=LC, help="folder with <TIC>.npz files")
    ap.add_argument("--list", type=Path, default=LIST, help="signals to check, one JSON object per line")
    a = ap.parse_args()
    signals = read_list(a.list)
    if a.all:
        signals = [q for q in signals if (a.lightcurves / f"{q['tic']}.npz").exists()]
    elif a.period:
        if a.epoch is None or a.duration is None:
            ap.error("--period also needs --epoch and --duration")
        signals = [dict(tic=a.tic, period=a.period, epoch=a.epoch, duration_h=a.duration)]
    else:
        signals = [q for q in signals if q["tic"] == a.tic]
        if not signals:
            ap.error(f"TIC {a.tic} is not in {a.list.name}; give --period, --epoch and --duration")
    jobs = [(a.lightcurves, q["tic"], q["period"], q["epoch"], q["duration_h"], a.min, a.max, not a.no_search)
            for q in signals]
    if a.all:
        pool = ProcessPoolExecutor(a.jobs)
        results = pool.map(_job, jobs)
    else:
        results = map(lambda j: measure(*j), jobs)
    for r in results:
        if a.json:
            print(json.dumps({k: round(v, 5) if isinstance(v, float) else v for k, v in r.items()}), flush=True)
        elif "error" in r:
            print(f"TIC {r['tic_id']}: {r['error']}", flush=True)
        elif a.all:
            tail = f"  blind search: {r['blind_match']}" if "blind_match" in r else ""
            print(f"{r['tic_id']:>11} P={r['period_days']:9.4f} d  depth={r['depth_ppm']:7.0f} ppm  S/N={r['snr']:5.1f}  "
                  f"events={r['events']:4d}  shifts as deep={r['shifts_as_deep']}/{r['shifts']}{tail}", flush=True)
        else:
            show(r)


if __name__ == "__main__":
    main()
