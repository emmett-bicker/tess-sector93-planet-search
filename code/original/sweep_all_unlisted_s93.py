"""Parallel 20-worker Modal sweep & 6-year multi-sector bulletproofing of ALL remaining unlisted
candidates from Astra (all 32), Neon (all 34), and Opus (top 40) on TESS Sector 93!
"""
import csv
import io
import json
import math
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import modal

app = modal.App("sweep-all-unlisted-s93")
img = modal.Image.debian_slim(python_version="3.11").pip_install(
    "numpy", "scipy", "pandas", "pyarrow", "astropy", "requests"
)
vol_qlp = modal.Volume.from_name("tess-sector93-qlp-v2", version=2)
vol_res = modal.Volume.from_name("tess-sector93-results")

ALREADY_VETTED = {
    394564171, 349897758, 418385335, 384268936, 303845679,
    343485889, 337353213, 343449278, 119668313, 365662265, 294154428,
    49392826, 364016940, 426019900, 219201065, 383312814, 300244461, 300137301,
}


@app.function(image=img, cpu=2, memory=4096, timeout=300, max_containers=24)
def vet_candidate(cand: dict):
    import numpy as np
    import requests
    from astropy.io import fits
    from scipy.optimize import least_squares

    tid = int(cand["tic_id"])
    ra, dec = float(cand["ra"]), float(cand["dec"])
    p_init, t0_init = float(cand["period_days"]), float(cand["epoch_btjd"])
    t16 = f"{tid:016d}"
    t_path = f"{t16[0:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:16]}"

    # 1) Live ExoFOP check (skip immediately if already TOI/CTOI/planet!)
    try:
        ef = requests.get(f"https://exofop.ipac.caltech.edu/tess/target.php?id={tid}&json", timeout=15).json()
        if ef.get("basic_info", {}).get("toi") or ef.get("planet_parameters") or ef.get("ctois"):
            return {"tic_id": tid, "who": cand["who"], "verdict": "ALREADY_ON_EXOFOP", "exofop": ef.get("basic_info", {}).get("toi")}
    except Exception:
        pass

    # 2) Gaia DR3 single-star + vari_eclipsing_binary check
    gaia = {}
    try:
        q = (
            f"SELECT TOP 4 g.source_id, g.phot_g_mean_mag, g.ruwe, g.non_single_star, g.radial_velocity_error, "
            f"eb.frequency AS gaia_eb_freq, vs.best_class_name AS gaia_vari, "
            f"DISTANCE(POINT('ICRS',g.ra,g.dec), POINT('ICRS',{ra},{dec}))*3600 AS sep "
            f"FROM gaiadr3.gaia_source AS g "
            f"LEFT JOIN gaiadr3.vari_eclipsing_binary AS eb ON g.source_id = eb.source_id "
            f"LEFT JOIN gaiadr3.vari_classifier_result AS vs ON g.source_id = vs.source_id "
            f"WHERE 1=CONTAINS(POINT('ICRS',g.ra,g.dec), CIRCLE('ICRS',{ra},{dec},0.006)) ORDER BY sep ASC"
        )
        r = requests.get("https://gea.esac.esa.int/tap-server/tap/sync",
                         params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=20)
        rows = list(csv.DictReader(io.StringIO(r.text))) if r.status_code == 200 else []
        if rows:
            t0g = rows[0]
            gaia = {
                "ruwe": round(float(t0g["ruwe"]), 3) if t0g.get("ruwe") else None,
                "nss": int(t0g["non_single_star"]) if t0g.get("non_single_star") else 0,
                "rv_err": round(float(t0g["radial_velocity_error"]), 2) if t0g.get("radial_velocity_error") else None,
                "gaia_eb": bool(t0g.get("gaia_eb_freq")),
                "gaia_vari": t0g.get("gaia_vari") or None,
            }
            if gaia["gaia_eb"]:
                return {"tic_id": tid, "who": cand["who"], "verdict": "REJECT_GAIA_EB", "gaia": gaia}
    except Exception:
        pass

    # 3) Fast probe available historical QLP sectors on S3 (S1..S98)
    def probe_s(s):
        u = f"https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp/s{s:04d}/{t_path}/hlsp_qlp_tess_ffi_s{s:04d}-{t16}_tess_v01_llc.fits"
        try:
            if requests.head(u, timeout=4).status_code == 200:
                return s
        except Exception:
            pass
        return None

    with ThreadPoolExecutor(max_workers=24) as ex:
        secs = sorted([s for s in ex.map(probe_s, range(1, 99)) if s is not None])
    if 93 not in secs:
        secs.append(93)
    # Cap at 10 spread-out sectors to keep fast
    if len(secs) > 10:
        step = max(1, len(secs) // 9)
        secs_use = sorted(set(secs[::step] + [secs[0], secs[-1], 93]))
    else:
        secs_use = secs

    def fetch_qlp(s):
        u = f"https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp/s{s:04d}/{t_path}/hlsp_qlp_tess_ffi_s{s:04d}-{t16}_tess_v01_llc.fits"
        try:
            r = requests.get(u, timeout=15)
            if r.status_code != 200:
                return None
            with fits.open(io.BytesIO(r.content), memmap=False) as hdul:
                d = hdul[1].data
                cols = set(d.columns.names)
                t = np.asarray(d["TIME"], dtype=np.float64)
                q = np.asarray(d["QUALITY"], dtype=np.int32)
                f = np.asarray(d["DET_FLUX"] if "DET_FLUX" in cols else d["KSPSAP_FLUX"], dtype=np.float64)
                if np.isfinite(f).sum() < 30 and "KSPSAP_FLUX" in cols:
                    f = np.asarray(d["KSPSAP_FLUX"], dtype=np.float64)
                ok = (q == 0) & np.isfinite(t) & np.isfinite(f)
                t, f = t[ok], f[ok]
                if len(t) < 20:
                    return None
                return s, t, f / np.nanmedian(f)
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=10) as ex:
        sdata = [x for x in ex.map(fetch_qlp, secs_use) if x is not None]
    if not sdata:
        return {"tic_id": tid, "who": cand["who"], "verdict": "NO_DATA"}

    sdata.sort(key=lambda x: x[0])
    all_t = np.concatenate([x[1] for x in sdata])
    all_f = np.concatenate([x[2] for x in sdata])
    loaded_secs = [x[0] for x in sdata]

    # Refine period across multi-year baseline
    p_best = p_init
    if len(loaded_secs) >= 2:
        def fscore(p_try):
            dt = ((all_t - t0_init + 0.5 * p_try) % p_try) - 0.5 * p_try
            mi = np.abs(dt) <= 0.045
            return (1.0 - float(np.nanmedian(all_f[mi]))) * math.sqrt(mi.sum()) if mi.sum() >= 5 else -1e9
        g1 = np.linspace(p_init * 0.996, p_init * 1.004, 801)
        p_best = float(g1[int(np.argmax([fscore(p) for p in g1]))])
        g2 = np.linspace(p_best - 0.0015, p_best + 0.0015, 401)
        p_best = float(g2[int(np.argmax([fscore(p) for p in g2]))])

    dt_all = ((all_t - t0_init + 0.5 * p_best) % p_best) - 0.5 * p_best
    out_m = (np.abs(dt_all) > 0.14) & (np.abs(np.abs(dt_all) - 0.5 * p_best) > 0.14)
    scatter = float(1.4826 * np.nanmedian(np.abs(all_f[out_m] - 1.0))) if out_m.sum() > 50 else 1e-3
    mw = np.abs(dt_all) <= min(0.30, 0.22 * p_best)

    def trap(params, x):
        dt0, dep, hdur, ffrac = params
        hdur = max(0.01, hdur); ffrac = np.clip(ffrac, 0.0, 0.95); hflat = hdur * ffrac
        ax = np.abs(x - dt0); y = np.ones_like(x); y[ax <= hflat] = 1.0 - dep
        mi = (ax > hflat) & (ax < hdur)
        if hdur > hflat:
            y[mi] = 1.0 - dep * (hdur - ax[mi]) / (hdur - hflat)
        return y

    try:
        res = least_squares(lambda p: trap(p, dt_all[mw]) - all_f[mw], [0.0, 0.005, 0.05, 0.5],
                            bounds=([-0.08, 1e-4, 0.01, 0.0], [0.08, 0.35, 0.25, 0.95]), loss="soft_l1", f_scale=scatter)
        dt0, dep, hdur, ffrac = [float(v) for v in res.x]
    except Exception:
        return {"tic_id": tid, "who": cand["who"], "verdict": "FIT_FAIL"}

    t0_best = t0_init + dt0
    dur_hr = 2.0 * hdur * 24.0
    rad = float(cand.get("radius") or 1.0)
    rp_re = round(rad * math.sqrt(dep) * 109.076, 2) if rad > 0 else None
    rp_rj = round(rp_re / 11.209, 2) if rp_re else None

    tr_nums = np.round((all_t - t0_best) / p_best).astype(int)
    dt_ref = all_t - (t0_best + tr_nums * p_best)
    in_core = np.abs(dt_ref) <= max(0.014, hdur * 0.72)
    snr_stack = round(dep / (scatter / math.sqrt(max(1, in_core.sum()))), 1)
    n_tr = int(len(np.unique(tr_nums[in_core]))) if in_core.sum() else 0

    m_odd = in_core & ((tr_nums % 2) != 0)
    m_evn = in_core & ((tr_nums % 2) == 0)
    oe_sig = None
    if m_odd.sum() >= 3 and m_evn.sum() >= 3 and scatter > 0:
        d_o = (1.0 - float(np.nanmedian(all_f[m_odd]))) * 1e6
        d_e = (1.0 - float(np.nanmedian(all_f[m_evn]))) * 1e6
        oe_sig = round(abs(d_o - d_e) / math.hypot(scatter * 1e6 / math.sqrt(m_odd.sum()), scatter * 1e6 / math.sqrt(m_evn.sum())), 2)

    # Full-orbit eccentric secondary eclipse scan
    phase_all = ((all_t - t0_best) % p_best) / p_best
    half_ph = max(0.002, (hdur * 0.7) / p_best)
    best_sec_sig, best_sec_ph = -99.0, None
    for ph0 in np.linspace(0.08, 0.92, 121):
        ms = np.abs(phase_all - ph0) <= half_ph
        if ms.sum() >= 5:
            ds = (1.0 - float(np.nanmedian(all_f[ms]))) * 1e6
            ss = ds / (scatter * 1e6 / math.sqrt(ms.sum())) if scatter > 0 else 0.0
            if ss > best_sec_sig:
                best_sec_sig, best_sec_ph = ss, round(float(ph0), 3)

    # Only spend TESScut calls on stars that pass light-curve physics!
    lc_pass = (
        snr_stack >= 7.5
        and ffrac >= 0.25
        and (rp_re is None or rp_re <= 20.0)
        and (oe_sig is None or oe_sig < 3.2)
        and best_sec_sig < 4.5
    )

    tc_res = {}
    if lc_pass:
        # Check S93 + 1 earlier sector on TESScut!
        check_secs = [93] + [s for s in loaded_secs if s != 93][:1]
        for s_c in check_secs:
            try:
                u = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra}&dec={dec}&y=11&x=11&sector={s_c}"
                r = requests.get(u, timeout=25)
                if r.status_code != 200 or len(r.content) < 5000:
                    tc_res[f"S{s_c}"] = {"err": f"http_{r.status_code}"}
                    continue
                zf = zipfile.ZipFile(io.BytesIO(r.content))
                fn = [n for n in zf.namelist() if n.endswith(".fits")][0]
                with fits.open(io.BytesIO(zf.read(fn)), memmap=False) as hdul:
                    tab = hdul[1].data
                    t_c = np.asarray(tab["TIME"], dtype=np.float64)
                    cube = np.asarray(tab["FLUX"], dtype=np.float64)
                    q_c = np.asarray(tab["QUALITY"], dtype=np.int32)
                ok = np.isfinite(t_c) & (q_c == 0)
                t_c, cube = t_c[ok], cube[ok]
                dt_c = ((t_c - t0_best + 0.5 * p_best) % p_best) - 0.5 * p_best
                mi = np.abs(dt_c) <= max(0.016, hdur * 0.7)
                mo = (np.abs(dt_c) > hdur * 1.6) & (np.abs(dt_c) <= hdur * 5.0)
                if mi.sum() < 3 or mo.sum() < 12:
                    tc_res[f"S{s_c}"] = {"err": f"in={int(mi.sum())}"}
                    continue
                diff = np.nanmedian(cube[mo], axis=0) - np.nanmedian(cube[mi], axis=0)
                bd = np.concatenate([diff[0, :], diff[-1, :], diff[1:-1, 0], diff[1:-1, -1]])
                dbg = diff - np.nanmedian(bd)
                bstd = float(1.4826 * np.nanmedian(np.abs(bd - np.nanmedian(bd))))
                py, px = [int(v) for v in np.unravel_index(int(np.nanargmax(dbg)), dbg.shape)]
                psnr = round(float(dbg[py, px]) / bstd, 1) if bstd > 0 else 0.0
                y0, y1 = max(0, py - 1), min(11, py + 2); x0, x1 = max(0, px - 1), min(11, px + 2)
                sd = np.clip(dbg[y0:y1, x0:x1], 0, None); yy, xx = np.mgrid[y0:y1, x0:x1]
                cy = float((yy * sd).sum() / sd.sum()) if sd.sum() > 0 else float(py)
                cx = float((xx * sd).sum() / sd.sum()) if sd.sum() > 0 else float(px)
                oimg = np.nanmedian(cube[mo], axis=0)
                obg = oimg - np.nanmedian(np.concatenate([oimg[0, :], oimg[-1, :], oimg[1:-1, 0], oimg[1:-1, -1]]))
                so = np.clip(obg[4:7, 4:7], 0, None); yyo, xxo = np.mgrid[4:7, 4:7]
                scy = float((yyo * so).sum() / so.sum()) if so.sum() > 0 else 5.0
                scx = float((xxo * so).sum() / so.sum()) if so.sum() > 0 else 5.0
                off_px = math.hypot(cy - scy, cx - scx)
                tc_res[f"S{s_c}"] = {"off_px": round(off_px, 2), "off_arcsec": round(off_px * 21.0, 1), "snr": psnr, "on_target": bool(off_px <= 0.55 and psnr >= 5.0)}
            except Exception as e:
                tc_res[f"S{s_c}"] = {"err": str(e)[:60]}

    n_on = sum(1 for v in tc_res.values() if v.get("on_target"))
    n_tc = sum(1 for v in tc_res.values() if "on_target" in v)
    ruwe = gaia.get("ruwe")
    if lc_pass and n_tc > 0 and n_on == n_tc and (ruwe is None or ruwe < 1.6) and gaia.get("nss", 0) == 0:
        verdict = "GOLD_NEW_PLANET_CANDIDATE"
    elif lc_pass and n_on >= 1:
        verdict = "SILVER_CANDIDATE"
    elif not lc_pass:
        verdict = "REJECT_LC_PHYSICS"
    else:
        verdict = "REJECT_OFF_TARGET"

    return {
        "tic_id": tid, "who": cand["who"], "verdict": verdict,
        "ra": round(ra, 5), "dec": round(dec, 5), "Tmag": cand.get("tessmag"), "R_star": round(rad, 2), "Teff": cand.get("teff"),
        "sectors_total": len(secs), "sectors_loaded": loaded_secs,
        "period_days": round(p_best, 6), "epoch_bjd_tdb": round(t0_best + 2457000.0, 5),
        "depth_ppm": round(dep * 1e6, 0), "dur_hr": round(dur_hr, 2), "flat_frac": round(ffrac, 2),
        "rp_rearth": rp_re, "rp_rjup": rp_rj, "snr_stack": snr_stack, "n_transits": n_tr,
        "oe_sig": oe_sig, "max_sec_sig": round(best_sec_sig, 2), "max_sec_ph": best_sec_ph,
        "gaia": gaia, "tesscut": tc_res,
    }


@app.function(image=img, cpu=4, memory=8192, timeout=900, volumes={"/qlp": vol_qlp, "/out": vol_res})
def run_sweep():
    import pandas as pd

    vol_qlp.reload(); vol_res.reload()
    known = set()  # cut for publication: here stars with an already known planet or candidate were read in
    cat = pd.read_parquet("/qlp/catalog.parquet").set_index("tic_id")

    by_tic = {}
    limits = {"astra": 100, "neon": 100, "opus": 45}
    for agent in ["astra", "neon", "opus"]:
        p = Path(f"/out/one_hour_runs/{agent}/predictions.jsonl")
        if not p.exists():
            continue
        rows = []
        for ln in p.open(errors="ignore"):
            if not ln.strip():
                continue
            try:
                d = json.loads(ln)
                tid = int(str(d["tic_id"]).strip().lstrip("0"))
                if tid in known or tid in ALREADY_VETTED:
                    continue
                rows.append((float(d["confidence"]), tid, float(d["period_days"]), float(d["epoch_btjd"])))
            except Exception:
                continue
        rows.sort(key=lambda x: -x[0])
        for rank, (conf, tid, per, ep) in enumerate(rows[:limits[agent]], 1):
            if tid not in cat.index:
                continue
            if tid not in by_tic:
                cr = cat.loc[tid]
                by_tic[tid] = {
                    "tic_id": tid, "period_days": per, "epoch_btjd": ep,
                    "who": f"{agent}#{rank}(c={conf:.2f})",
                    "ra": float(cr["ra"]), "dec": float(cr["dec"]),
                    "tessmag": round(float(cr["tessmag"]), 2) if pd.notna(cr["tessmag"]) else None,
                    "radius": float(cr["radius"]) if pd.notna(cr["radius"]) else 1.0,
                    "teff": round(float(cr["teff"]), 0) if pd.notna(cr["teff"]) else None,
                }
            else:
                by_tic[tid]["who"] += f" + {agent}#{rank}"

    cands = list(by_tic.values())
    print(f"[sweep] Vetting {len(cands)} remaining unique unlisted candidates in parallel across 24 workers...", flush=True)
    results = list(vet_candidate.map(cands, return_exceptions=True))
    clean = [r for r in results if isinstance(r, dict)]
    order = {"GOLD_NEW_PLANET_CANDIDATE": 0, "SILVER_CANDIDATE": 1, "ALREADY_ON_EXOFOP": 2, "REJECT_OFF_TARGET": 3, "REJECT_LC_PHYSICS": 4, "REJECT_GAIA_EB": 5}
    clean.sort(key=lambda x: (order.get(x.get("verdict", ""), 9), -(x.get("snr_stack") or 0)))
    return json.dumps({"n_swept": len(clean), "results": clean}, indent=2, default=float)


@app.local_entrypoint()
def main():
    raw = run_sweep.remote()
    out = (Path(__file__).resolve().parent / "output" / "s93_all_unlisted_bulletproof.json")
    out.write_text(raw)
    d = json.loads(raw)
    from collections import Counter
    vc = Counter(r["verdict"] for r in d["results"])
    print("SWEEP COUNTS:", dict(vc))
    for r in d["results"]:
        if r["verdict"] in ("GOLD_NEW_PLANET_CANDIDATE", "SILVER_CANDIDATE"):
            print(json.dumps(r))
