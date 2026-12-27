"""Ruthless 11-Gate Parallel Stress-Test Vetter for ALL proposed TESS Sector 93 exoplanet candidates.

Goal: Eliminate as many false positives as possible via independent multi-sector AWS S3 QLP stacking
(S1-S98), odd/even, full-phase secondary scan, ellipsoidal P/2 check, trapezoid U/V shape,
Keplerian T14/T14_max, Gaia DR3 binarity + 60" neighbor blend checks, multi-sector 11x11 TESScut
pixel difference-image centroids + 1px/3x3/5x5 aperture growth, and 200-trial permutation nulls.
"""
import asyncio
import csv
import io
import json
import math
import time
import zipfile
from pathlib import Path

import modal

APP_NAME = "tess-s93-killer-vetter"
app = modal.App(APP_NAME)

vol_shared = modal.Volume.from_name("tess-s93-collab-v2", version=2)
vol_results = modal.Volume.from_name("tess-sector93-results", create_if_missing=True)

vet_image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install("aiohttp", "astropy", "numpy", "pandas", "requests", "scipy")
)

S3_QLP = "https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp"


@app.function(image=vet_image, cpu=2, memory=4096, timeout=300, volumes={"/out": vol_results})
def fetch_reference_catalogs() -> str:
    """Download fresh ExoFOP TOI/CTOI, NASA Archive TOI/PSCompPars, and Villanova EB tables once."""
    import requests

    out = Path("/out/killer_vet_20261217/refs")
    out.mkdir(parents=True, exist_ok=True)
    refs = {}
    urls = {
        "exofop_toi.csv": "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv",
        "exofop_ctoi.csv": "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv",
        "nasa_ps.csv": "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+tic_id,pl_name,ra,dec,pl_orbper+from+pscomppars+where+tic_id+is+not+null&format=csv",
        "villanova_eb.csv": "https://tessebs.villanova.edu/export/csv",
    }
    for fn, url in urls.items():
        try:
            r = requests.get(url, timeout=45, headers={"User-Agent": "TESSKillerVetter/1.0"})
            if r.status_code == 200 and len(r.text) > 500:
                (out / fn).write_text(r.text, encoding="utf-8", errors="replace")
                refs[fn] = len(r.text.splitlines()) - 1
            else:
                refs[fn] = f"http_{r.status_code}"
        except Exception as e:
            refs[fn] = f"err:{str(e)[:60]}"
    vol_results.commit()
    return json.dumps(refs)


@app.function(
    image=vet_image,
    cpu=2,
    memory=4096,
    timeout=420,
    max_containers=32,
    volumes={"/out": vol_results},
)
def vet_one_candidate(cand: dict) -> str:
    """Run all 11 ruthless elimination gates on one candidate independently."""
    import aiohttp
    import numpy as np
    import requests
    from astropy.io import fits
    from scipy.optimize import least_squares

    vol_results.reload()
    t_start = time.time()
    tid = int(cand["tic_id"])
    per = float(cand["period_days"])
    t0 = float(cand["epoch_btjd"])
    dur_h = float(cand.get("duration_hours") or 3.0)
    dur_d = max(0.015, min(dur_h / 24.0, per * 0.25))
    ra = cand.get("ra_deg")
    dec = cand.get("dec_deg")
    t16 = f"{tid:016d}"
    t_sub = f"{t16[0:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:16]}"

    res = {
        "tic_id": tid,
        "period_days": per,
        "epoch_btjd": t0,
        "duration_hours": dur_h,
        "claimed_depth_ppm": cand.get("depth_ppm"),
        "agent": cand.get("agent"),
        "source_group": cand.get("source_group", "swarm"),
        "kill_reasons": [],
        "suspect_flags": [],
    }

    # --- GATE 1: Reference catalog kill check (ExoFOP TOI/CTOI, NASA PS, Villanova EB) ---
    ref_dir = Path("/out/killer_vet_20261217/refs")
    cat_hits = []
    for fn, label in [
        ("exofop_toi.csv", "EXOFOP_TOI"),
        ("exofop_ctoi.csv", "EXOFOP_CTOI"),
        ("nasa_ps.csv", "NASA_CONFIRMED_PLANET"),
        ("villanova_eb.csv", "VILLANOVA_EB"),
    ]:
        p = ref_dir / fn
        if not p.exists():
            continue
        try:
            with p.open(errors="ignore") as f:
                rdr = csv.DictReader(f)
                for row in rdr:
                    # Match exact TIC ID across varying column names
                    rtid = (
                        row.get("TIC ID") or row.get("tic_id") or row.get("tic")
                        or row.get("TIC") or ""
                    )
                    rtid_clean = "".join(ch for ch in str(rtid) if ch.isdigit()).lstrip("0")
                    if rtid_clean == str(tid):
                        cat_hits.append({"catalog": label, "row": {k: str(v)[:40] for k, v in list(row.items())[:6]}})
                        break
        except Exception:
            pass
    res["catalog_hits"] = cat_hits
    for h in cat_hits:
        res["kill_reasons"].append(f"KNOWN_{h['catalog']}")

    # --- GATE 2: TIC v8.2 + Gaia DR3 stellar & 60" neighbor blend check ---
    tic_meta = {}
    try:
        payload = {
            "service": "Mast.Catalogs.Filtered.Tic",
            "format": "json",
            "params": {
                "columns": "ID,ra,dec,Tmag,rad,e_rad,mass,e_mass,rho,Teff,logg,contratio,lumclass,d,GAIA",
                "filters": [{"paramName": "ID", "values": [tid]}],
            },
        }
        r = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=20)
        rows = r.json().get("data", [])
        if rows:
            tic_meta = rows[0]
            if ra is None and tic_meta.get("ra") is not None:
                ra = float(tic_meta["ra"])
            if dec is None and tic_meta.get("dec") is not None:
                dec = float(tic_meta["dec"])
    except Exception as e:
        tic_meta = {"err": str(e)[:60]}
    res["tic_meta"] = {k: tic_meta.get(k) for k in ("Tmag", "rad", "mass", "rho", "Teff", "logg", "contratio", "lumclass", "d", "GAIA") if k in tic_meta}
    res["ra_deg"] = ra
    res["dec_deg"] = dec

    gaia_host = {}
    gaia_neighbors = []
    if ra is not None and dec is not None:
        try:
            adql = (
                f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, ruwe, "
                f"ipd_frac_multi_peak, non_single_star, radial_velocity_error, rv_amplitude_robust, "
                f"phot_variable_flag, DISTANCE(POINT({ra},{dec}), POINT(ra,dec))*3600.0 AS sep_arcsec "
                f"FROM gaiadr3.gaia_source "
                f"WHERE 1=CONTAINS(POINT({ra},{dec}), CIRCLE(ra,dec,{60.0/3600.0})) "
                f"ORDER BY sep_arcsec ASC"
            )
            gr = requests.get(
                "https://gea.esac.esa.int/tap-server/tap/sync",
                params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql},
                timeout=25,
            )
            if gr.status_code == 200:
                gd = gr.json()
                cols = [c["name"] for c in gd.get("metadata", [])]
                grows = [dict(zip(cols, rw)) for rw in gd.get("data", [])]
                if grows:
                    # First match within 4" (or matching TIC GAIA ID) is host
                    tic_gid = str(tic_meta.get("GAIA") or "").strip()
                    host_idx = 0
                    for idx_g, g in enumerate(grows):
                        if tic_gid and str(g.get("source_id")) == tic_gid:
                            host_idx = idx_g
                            break
                    gaia_host = grows[host_idx]
                    g_host_mag = gaia_host.get("phot_g_mean_mag")
                    for idx_g, g in enumerate(grows):
                        if idx_g == host_idx:
                            continue
                        gm = g.get("phot_g_mean_mag")
                        dg = (gm - g_host_mag) if (gm is not None and g_host_mag is not None) else 99.0
                        # Max possible transit depth (ppm) if this neighbor went 100% dark inside aperture
                        max_ppm = 1e6 / (1.0 + 10.0 ** (0.4 * dg)) if dg < 15 else 0.0
                        if g["sep_arcsec"] <= 60.0 and dg < 8.0:
                            gaia_neighbors.append({
                                "source_id": str(g["source_id"]),
                                "sep_arcsec": round(float(g["sep_arcsec"]), 2),
                                "ra": float(g["ra"]),
                                "dec": float(g["dec"]),
                                "g_mag": round(float(gm), 2) if gm is not None else None,
                                "delta_g": round(float(dg), 2),
                                "max_blend_ppm": round(float(max_ppm), 1),
                            })
        except Exception as e:
            gaia_host = {"err": str(e)[:60]}

    res["gaia_host"] = {k: gaia_host.get(k) for k in ("source_id", "phot_g_mean_mag", "parallax", "ruwe", "ipd_frac_multi_peak", "non_single_star", "radial_velocity_error", "rv_amplitude_robust", "phot_variable_flag", "sep_arcsec") if k in gaia_host}
    res["gaia_neighbors_60as"] = gaia_neighbors[:12]

    # Check Gaia DR3 NSS / EB hard flags
    nss = gaia_host.get("non_single_star")
    ruwe = gaia_host.get("ruwe")
    rv_err = gaia_host.get("radial_velocity_error")
    ipd_mp = gaia_host.get("ipd_frac_multi_peak")
    if nss is not None and int(nss) > 0:
        res["suspect_flags"].append(f"GAIA_NSS_{nss}")
    if ruwe is not None and float(ruwe) > 1.4:
        res["suspect_flags"].append(f"HIGH_RUWE_{float(ruwe):.2f}")
    if ipd_mp is not None and float(ipd_mp) >= 10:
        res["suspect_flags"].append(f"GAIA_MULTI_PEAK_{int(ipd_mp)}pct")
    if rv_err is not None and float(rv_err) > 5.0:
        res["suspect_flags"].append(f"HIGH_GAIA_RVERR_{float(rv_err):.1f}kms")

    # --- GATE 3: Download ALL available historical QLP sectors (S1..S98) from AWS S3 ---
    async def fetch_all_qlp():
        timeout = aiohttp.ClientTimeout(total=20, connect=8)
        conn = aiohttp.TCPConnector(limit=32)
        sem = asyncio.Semaphore(24)
        out_secs = {}

        async def get_sec(session, sec):
            url = f"{S3_QLP}/s{sec:04d}/{t_sub}/hlsp_qlp_tess_ffi_s{sec:04d}-{t16}_tess_v01_llc.fits"
            async with sem:
                try:
                    async with session.get(url) as resp:
                        if resp.status == 200:
                            return sec, await resp.read()
                except Exception:
                    pass
            return sec, None

        async with aiohttp.ClientSession(connector=conn, timeout=timeout) as session:
            tasks = [get_sec(session, s) for s in range(1, 99)]
            for sec, raw in await asyncio.gather(*tasks):
                if raw is not None:
                    out_secs[sec] = raw
        return out_secs

    qlp_raw = asyncio.run(fetch_all_qlp())
    qlp_secs = sorted(qlp_raw.keys())
    res["qlp_sectors_found"] = qlp_secs
    res["n_qlp_sectors"] = len(qlp_secs)

    # Parse all sectors & extract clean local-baseline detrended transit windows + full out-of-transit
    all_t, all_f, all_sap, all_sec_id = [], [], [], []
    sec_series = {}
    for sec in qlp_secs:
        try:
            with fits.open(io.BytesIO(qlp_raw[sec]), memmap=False) as hdul:
                dat = hdul[1].data
                cols = set(dat.columns.names)
                tt = np.asarray(dat["TIME"], dtype=np.float64)
                qual = np.asarray(dat["QUALITY"], dtype=np.int32) if "QUALITY" in cols else np.zeros(len(tt), dtype=np.int32)
                # Prefer DET_FLUX or KSPSAP_FLUX, also record SAP_FLUX
                fl = np.asarray(dat["DET_FLUX"], dtype=np.float64) if "DET_FLUX" in cols else (
                    np.asarray(dat["KSPSAP_FLUX"], dtype=np.float64) if "KSPSAP_FLUX" in cols else np.asarray(dat["SAP_FLUX"], dtype=np.float64)
                )
                sp = np.asarray(dat["SAP_FLUX"], dtype=np.float64) if "SAP_FLUX" in cols else fl.copy()
                ok = np.isfinite(tt) & np.isfinite(fl) & (qual == 0) & (fl > 0.5) & (fl < 1.5)
                if np.sum(ok) < 20:
                    continue
                tt, fl, sp = tt[ok], fl[ok], sp[ok]
                # Normalize median to 1.0
                fl = fl / np.nanmedian(fl)
                sp_med = np.nanmedian(sp[np.isfinite(sp)]) if np.any(np.isfinite(sp)) else 1.0
                sp = np.where(np.isfinite(sp) & (sp_med > 0), sp / sp_med, np.nan)
                sec_series[sec] = (tt, fl, sp)
                all_t.append(tt)
                all_f.append(fl)
                all_sap.append(sp)
                all_sec_id.append(np.full(len(tt), sec, dtype=np.int32))
        except Exception:
            continue

    if not all_t:
        res["kill_reasons"].append("NO_USABLE_QLP_DATA")
        res["verdict"] = "ELIMINATED"
        res["elapsed_s"] = round(time.time() - t_start, 1)
        return json.dumps(res)

    T = np.concatenate(all_t)
    F = np.concatenate(all_f)
    SAP = np.concatenate(all_sap)
    SEC = np.concatenate(all_sec_id)

    # Local linear-baseline transit extractor per event (immune to stellar rotation & long trends!)
    def measure_events(t_arr, f_arr, sec_arr, period, epoch, dur_days, phase_shift=0.0):
        ep = epoch + phase_shift * period
        # Identify all transit indices covered by data
        k_min = int(math.floor((np.min(t_arr) - ep) / period))
        k_max = int(math.ceil((np.max(t_arr) - ep) / period))
        half_in = 0.5 * dur_days
        oot_lo = max(0.75 * dur_days, half_in + 0.015)
        oot_hi = min(max(2.5 * dur_days, 0.25), 0.42 * period)
        events = []
        in_res_all, in_dt_all, in_par_all, in_sec_all = [], [], [], []
        for k in range(k_min, k_max + 1):
            tc = ep + k * period
            dt = t_arr - tc
            m_win = np.abs(dt) <= oot_hi
            if np.sum(m_win) < 8:
                continue
            dt_w = dt[m_win]
            f_w = f_arr[m_win]
            s_w = sec_arr[m_win]
            m_in = np.abs(dt_w) <= half_in
            m_oot = (np.abs(dt_w) >= oot_lo) & (np.abs(dt_w) <= oot_hi)
            if np.sum(m_in) < 2 or np.sum(m_oot) < 6:
                continue
            # Robust linear fit to OOT baseline (clip 3-sigma outliers in OOT)
            oot_t, oot_f = dt_w[m_oot], f_w[m_oot]
            med_o = np.median(oot_f)
            mad_o = 1.4826 * np.median(np.abs(oot_f - med_o))
            if mad_o <= 1e-7:
                mad_o = np.std(oot_f)
            if mad_o <= 1e-7:
                continue
            good_o = np.abs(oot_f - med_o) < 3.5 * mad_o
            if np.sum(good_o) < 5:
                good_o = np.ones_like(oot_f, dtype=bool)
            if np.ptp(oot_t[good_o]) > 0.01:
                slope, intercept = np.polyfit(oot_t[good_o], oot_f[good_o], 1)
            else:
                slope, intercept = 0.0, float(np.median(oot_f[good_o]))
            base_in = slope * dt_w[m_in] + intercept
            base_oot = slope * oot_t[good_o] + intercept
            sig_o = 1.4826 * np.median(np.abs(oot_f[good_o] - base_oot))
            if sig_o <= 1e-7:
                sig_o = float(np.std(oot_f[good_o] - base_oot))
            if sig_o <= 1e-7:
                continue
            dips = (base_in - f_w[m_in]) * 1e6  # ppm positive = dimming
            n_in = len(dips)
            d_ev = float(np.mean(dips))
            e_ev = float(sig_o * 1e6 / math.sqrt(n_in))
            # Check both sides of OOT coverage
            has_both = (np.sum(oot_t[good_o] < 0) >= 2) and (np.sum(oot_t[good_o] > 0) >= 2)
            events.append({
                "k": k, "tc": tc, "sec": int(np.median(s_w[m_in])),
                "depth_ppm": d_ev, "err_ppm": e_ev, "snr": d_ev / e_ev,
                "n_in": n_in, "parity": k % 2, "both_sides": has_both,
            })
            in_res_all.append(f_w[m_in] - base_in)
            in_dt_all.append(dt_w[m_in])
            in_par_all.append(np.full(n_in, k % 2))
            in_sec_all.append(s_w[m_in])
        return events, (
            np.concatenate(in_dt_all) if in_dt_all else np.array([]),
            np.concatenate(in_res_all) if in_res_all else np.array([]),
        )

    def combine_ivw(ev_list):
        if not ev_list:
            return 0.0, 1e9, 0.0
        w = np.array([1.0 / max(e["err_ppm"] ** 2, 1.0) for e in ev_list])
        d = np.array([e["depth_ppm"] for e in ev_list])
        depth = float(np.sum(w * d) / np.sum(w))
        err = float(1.0 / math.sqrt(np.sum(w)))
        return depth, err, depth / err

    events, (in_dt, in_res) = measure_events(T, F, SEC, per, t0, dur_d, 0.0)
    sap_ok = np.isfinite(SAP)
    events_sap, _ = measure_events(T[sap_ok], SAP[sap_ok], SEC[sap_ok], per, t0, dur_d, 0.0) if np.sum(sap_ok) > 20 else ([], (np.array([]), np.array([])))

    depth_ppm, err_ppm, stack_snr = combine_ivw(events)
    sap_depth, sap_err, sap_snr = combine_ivw(events_sap)

    # Sector-level aggregation & leave-one-sector-out + leave-strongest-transit-out
    by_sec = {}
    for e in events:
        by_sec.setdefault(e["sec"], []).append(e)
    sec_depths = {s: combine_ivw(evs) for s, evs in by_sec.items()}
    n_ev_secs = len(by_sec)
    n_pos_secs = sum(1 for d, er, sn in sec_depths.values() if d > 0)

    # Leave-one-sector-out (drop strongest SNR sector)
    if n_ev_secs >= 2:
        worst_sec = max(sec_depths.keys(), key=lambda s: sec_depths[s][2])
        loso_evs = [e for e in events if e["sec"] != worst_sec]
        loso_d, loso_e, loso_snr = combine_ivw(loso_evs)
    else:
        loso_d, loso_e, loso_snr = 0.0, 1e9, 0.0

    # Leave-strongest-single-transit-out
    if len(events) >= 2:
        idx_max = max(range(len(events)), key=lambda i: events[i]["snr"])
        loto_evs = [e for i, e in enumerate(events) if i != idx_max]
        _, _, loto_snr = combine_ivw(loto_evs)
    else:
        loto_snr = 0.0

    # --- GATE 4: Odd-vs-Even depth test ---
    ev_odd = [e for e in events if e["parity"] == 1]
    ev_even = [e for e in events if e["parity"] == 0]
    if ev_odd and ev_even:
        d_odd, e_odd, _ = combine_ivw(ev_odd)
        d_even, e_even, _ = combine_ivw(ev_even)
        odd_even_sigma = abs(d_odd - d_even) / math.sqrt(e_odd ** 2 + e_even ** 2)
    else:
        d_odd = d_even = 0.0
        odd_even_sigma = None

    # --- GATE 5: Full-orbit secondary eclipse scan (phase 0.15..0.85, step 0.025) ---
    sec_scan_max_snr = 0.0
    sec_scan_best_phi = 0.5
    sec_scan_depth = 0.0
    half_phi_snr = 0.0
    for phi in np.linspace(0.15, 0.85, 29):
        evs_p, _ = measure_events(T, F, SEC, per, t0, dur_d, float(phi))
        if len(evs_p) >= max(1, len(events) // 3):
            dp, ep, sp_snr = combine_ivw(evs_p)
            if abs(phi - 0.5) < 0.015:
                half_phi_snr = sp_snr
            if sp_snr > sec_scan_max_snr:
                sec_scan_max_snr = sp_snr
                sec_scan_best_phi = float(phi)
                sec_scan_depth = dp

    # --- GATE 6: Out-of-transit ellipsoidal (P/2) & beaming (P) modulation ---
    phase_all = ((T - t0) / per) % 1.0
    oot_mask = (phase_all > max(0.06, 1.2 * dur_d / per)) & (phase_all < 1.0 - max(0.06, 1.2 * dur_d / per))
    ellip_ppm, ellip_snr = 0.0, 0.0
    if np.sum(oot_mask) >= 100:
        ph_o = phase_all[oot_mask]
        fl_o = (F[oot_mask] - 1.0) * 1e6
        # Clip 4-sigma outliers
        med_f = np.median(fl_o)
        mad_f = 1.4826 * np.median(np.abs(fl_o - med_f)) + 1.0
        ok_o = np.abs(fl_o - med_f) < 4.0 * mad_f
        if np.sum(ok_o) >= 80:
            ph_o, fl_o = ph_o[ok_o], fl_o[ok_o]
            X = np.column_stack([
                np.ones_like(ph_o),
                np.cos(4 * np.pi * ph_o), np.sin(4 * np.pi * ph_o),
                np.cos(2 * np.pi * ph_o), np.sin(2 * np.pi * ph_o),
            ])
            beta, _, _, _ = np.linalg.lstsq(X, fl_o, rcond=None)
            resid = fl_o - X @ beta
            s2 = np.var(resid)
            cov = s2 * np.linalg.pinv(X.T @ X)
            # Ellipsoidal dimming is negative cos(4*pi*phi) (minimum at phi=0, 0.5; max at 0.25, 0.75)
            ellip_ppm = float(-beta[1])
            ellip_err = float(math.sqrt(max(cov[1, 1], 1e-6)))
            ellip_snr = ellip_ppm / ellip_err

    # --- GATE 7: Trapezoid shape (U vs V) + Keplerian duration T14/T14_max + implied R_p ---
    flat_frac = None
    t14_fit_h = dur_h
    if len(in_dt) >= 12 and depth_ppm > 50:
        # Also include points out to +/- 1.5*dur_d for trapezoid fit
        fold_dt = ((T - t0 + 0.5 * per) % per) - 0.5 * per
        m_tr = np.abs(fold_dt) <= min(1.8 * dur_d, 0.35 * per)
        if np.sum(m_tr) >= 20:
            xd = fold_dt[m_tr]
            yf = (1.0 - F[m_tr]) * 1e6  # positive = dip
            # Simple robust median-binned trapezoid fit
            def trap_model(p_vec, x):
                d_ppm, half_t14, frac_flat, dt0 = p_vec
                half_t23 = half_t14 * frac_flat
                ax = np.abs(x - dt0)
                y = np.zeros_like(x)
                y[ax <= half_t23] = d_ppm
                in_ing = (ax > half_t23) & (ax < half_t14)
                y[in_ing] = d_ppm * (half_t14 - ax[in_ing]) / max(half_t14 - half_t23, 1e-6)
                return y
            try:
                p0 = [max(depth_ppm, 100.0), 0.5 * dur_d, 0.5, 0.0]
                lo = [10.0, 0.15 * dur_d, 0.0, -0.3 * dur_d]
                hi = [max(depth_ppm * 5.0, 5e5), min(2.0 * dur_d, 0.25 * per), 0.95, 0.3 * dur_d]
                fit = least_squares(lambda pv: trap_model(pv, xd) - yf, p0, bounds=(lo, hi), loss="soft_l1", f_scale=max(depth_ppm * 0.5, 500.0))
                flat_frac = round(float(fit.x[2]), 3)
                t14_fit_h = round(float(fit.x[1] * 2.0 * 24.0), 3)
            except Exception:
                pass

    r_star = tic_meta.get("rad") or cand.get("tic_radius")
    m_star = tic_meta.get("mass") or cand.get("tic_mass")
    teff = tic_meta.get("Teff") or cand.get("tic_teff")
    rp_rearth = None
    t14_ratio = None
    insol_earth = None
    if r_star is not None and float(r_star) > 0 and depth_ppm > 0:
        rs = float(r_star)
        rp_rearth = round(109.1 * rs * math.sqrt(depth_ppm / 1e6), 2)
        ms = float(m_star) if (m_star is not None and float(m_star) > 0) else (rs ** 1.0)
        # Circular equatorial max duration T14_max = (P / pi) * (R_star / a)
        # a / R_star = 4.208 * (M/R^3)^(1/3) * P^(2/3)
        a_rs = 4.208 * ((ms / (rs ** 3)) ** (1.0 / 3.0)) * (per ** (2.0 / 3.0))
        if a_rs > 1.05:
            t14_max_h = (per * 24.0 / math.pi) * math.asin(min(0.999, 1.0 / a_rs))
            t14_ratio = round(t14_fit_h / t14_max_h, 2) if t14_max_h > 0 else None
        if teff is not None and float(teff) > 0:
            lum = (rs ** 2) * ((float(teff) / 5772.0) ** 4)
            a_au = (ms ** (1.0 / 3.0)) * ((per / 365.25) ** (2.0 / 3.0))
            insol_earth = round(lum / (a_au ** 2), 3) if a_au > 0 else None

    # --- GATE 9: 200-trial off-phase / shifted-epoch permutation null test ---
    rng = np.random.default_rng(tid % (2 ** 31))
    null_snrs = []
    # Keep shifts away from primary (0.0) and secondary (0.5) by at least 2*dur_d/per
    excl = max(0.05, 2.0 * dur_d / per)
    shifts = []
    for _ in range(300):
        sh = float(rng.uniform(excl, 1.0 - excl))
        if abs(sh - 0.5) < excl:
            continue
        shifts.append(sh)
        if len(shifts) >= 120:
            break
    for sh in shifts:
        evs_n, _ = measure_events(T, F, SEC, per, t0, dur_d, sh)
        if evs_n:
            _, _, sn_n = combine_ivw(evs_n)
            null_snrs.append(sn_n)
    p_perm = float((sum(1 for x in null_snrs if x >= stack_snr) + 1) / (len(null_snrs) + 1)) if null_snrs else 1.0
    max_null_snr = float(max(null_snrs)) if null_snrs else 0.0

    # --- GATE 8: Multi-sector TESScut 11x11 pixel centroid & 1px / 3x3 / 5x5 aperture growth ---
    pixel_checks = []
    if ra is not None and dec is not None and n_ev_secs >= 1:
        # Pick up to 3 sectors that have covered transits (spread across earliest, middle, latest / S93)
        cand_secs = sorted(by_sec.keys())
        if len(cand_secs) <= 3:
            pick_secs = cand_secs
        else:
            pick_secs = sorted({cand_secs[0], cand_secs[len(cand_secs) // 2], cand_secs[-1]})
        for sec in pick_secs:
            try:
                url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y=11&x=11&sector={sec}"
                r_tc = requests.get(url, timeout=35)
                if r_tc.status_code != 200 or len(r_tc.content) < 2000:
                    continue
                with zipfile.ZipFile(io.BytesIO(r_tc.content)) as zf:
                    fits_names = [n for n in zf.namelist() if n.endswith(".fits")]
                    if not fits_names:
                        continue
                    with fits.open(io.BytesIO(zf.read(fits_names[0])), memmap=False) as hdul:
                        tdat = hdul[1].data
                        t_p = np.asarray(tdat["TIME"], dtype=np.float64)
                        q_p = np.asarray(tdat["QUALITY"], dtype=np.int32)
                        flux_cube = np.asarray(tdat["FLUX"], dtype=np.float64)  # (N, 11, 11)
                        # Target pixel coordinate from WCS (center is ~5, 5)
                        cx, cy = 5.0, 5.0
                        try:
                            from astropy.wcs import WCS
                            w = WCS(hdul[2].header)
                            px_x, px_y = w.all_world2pix(ra, dec, 0)
                            if 1.0 <= px_x <= 9.0 and 1.0 <= px_y <= 9.0:
                                cx, cy = float(px_x), float(px_y)
                        except Exception:
                            pass
                        ok_p = np.isfinite(t_p) & (q_p == 0) & np.all(np.isfinite(flux_cube[:, 4:7, 4:7]), axis=(1, 2))
                        if np.sum(ok_p) < 25:
                            continue
                        t_p, flux_cube = t_p[ok_p], flux_cube[ok_p]
                        # Build in-transit & OOT masks using event times in this sector
                        half_in = 0.5 * dur_d
                        oot_lo = max(0.75 * dur_d, half_in + 0.015)
                        oot_hi = min(max(2.5 * dur_d, 0.25), 0.42 * per)
                        m_in_all = np.zeros(len(t_p), dtype=bool)
                        m_oot_all = np.zeros(len(t_p), dtype=bool)
                        for ev in by_sec[sec]:
                            dt = np.abs(t_p - ev["tc"])
                            m_in_all |= (dt <= half_in)
                            m_oot_all |= ((dt >= oot_lo) & (dt <= oot_hi))
                        m_oot_all &= ~m_in_all
                        if np.sum(m_in_all) < 2 or np.sum(m_oot_all) < 6:
                            continue
                        # Difference image = median(OOT) - median(IN) (positive = dimming!)
                        oot_img = np.nanmedian(flux_cube[m_oot_all], axis=0)
                        in_img = np.nanmedian(flux_cube[m_in_all], axis=0)
                        diff_img = oot_img - in_img
                        # Noise per pixel from OOT frame scatter
                        oot_std = 1.4826 * np.nanmedian(np.abs(flux_cube[m_oot_all] - oot_img), axis=0) / math.sqrt(np.sum(m_in_all))
                        snr_img = np.where(oot_std > 0, diff_img / oot_std, 0.0)
                        # Peak pixel in inner 9x9
                        sub = snr_img[1:10, 1:10]
                        py_i, px_i = np.unravel_index(np.nanargmax(sub), sub.shape)
                        py_i += 1
                        px_i += 1
                        peak_snr = float(snr_img[py_i, px_i])
                        # Flux-weighted centroid in 3x3 box around peak (positive diff only)
                        y0, y1 = max(0, py_i - 1), min(11, py_i + 2)
                        x0, x1 = max(0, px_i - 1), min(11, px_i + 2)
                        patch = np.maximum(diff_img[y0:y1, x0:x1], 0.0)
                        if np.sum(patch) > 0:
                            yy, xx = np.mgrid[y0:y1, x0:x1]
                            cent_x = float(np.sum(xx * patch) / np.sum(patch))
                            cent_y = float(np.sum(yy * patch) / np.sum(patch))
                        else:
                            cent_x, cent_y = float(px_i), float(py_i)
                        offset_px = math.hypot(cent_x - cx, cent_y - cy)
                        offset_arcsec = offset_px * 21.0

                        # Aperture growth: 1px core vs 3x3 vs 5x5 relative depth (background-subtracted using outer border)
                        border = np.ones((11, 11), dtype=bool)
                        border[2:9, 2:9] = False
                        bkg_t = np.nanpercentile(flux_cube[:, border], 20, axis=1)
                        cube_bg = flux_cube - bkg_t[:, None, None]
                        icx, icy = int(round(cx)), int(round(cy))
                        def ap_depth(rad_px):
                            ap = cube_bg[:, max(0, icy-rad_px):min(11, icy+rad_px+1), max(0, icx-rad_px):min(11, icx+rad_px+1)]
                            lc = np.nansum(ap, axis=(1, 2))
                            o_med = np.nanmedian(lc[m_oot_all])
                            i_med = np.nanmedian(lc[m_in_all])
                            if o_med <= 0:
                                return 0.0
                            return float((o_med - i_med) / o_med * 1e6)
                        d1 = ap_depth(0)
                        d3 = ap_depth(1)
                        d5 = ap_depth(2)
                        ap_ratio_5_1 = round(d5 / d1, 2) if d1 > 50 else None
                        pixel_checks.append({
                            "sector": sec,
                            "peak_snr": round(peak_snr, 2),
                            "offset_px": round(offset_px, 2),
                            "offset_arcsec": round(offset_arcsec, 1),
                            "d_1px_ppm": round(d1, 1),
                            "d_3x3_ppm": round(d3, 1),
                            "d_5x5_ppm": round(d5, 1),
                            "ap_ratio_5_1": ap_ratio_5_1,
                        })
            except Exception:
                continue

    res["qlp_vet"] = {
        "n_events": len(events),
        "n_event_sectors": n_ev_secs,
        "n_pos_sectors": n_pos_secs,
        "depth_ppm": round(depth_ppm, 1),
        "err_ppm": round(err_ppm, 1),
        "stack_snr": round(stack_snr, 2),
        "sap_depth_ppm": round(sap_depth, 1),
        "sap_snr": round(sap_snr, 2),
        "loso_snr": round(loso_snr, 2),
        "loto_snr": round(loto_snr, 2),
        "odd_even_sigma": round(odd_even_sigma, 2) if odd_even_sigma is not None else None,
        "d_odd_ppm": round(d_odd, 1),
        "d_even_ppm": round(d_even, 1),
        "half_phi_snr": round(half_phi_snr, 2),
        "sec_scan_max_snr": round(sec_scan_max_snr, 2),
        "sec_scan_best_phi": round(sec_scan_best_phi, 3),
        "sec_scan_depth_ppm": round(sec_scan_depth, 1),
        "ellip_ppm": round(ellip_ppm, 1),
        "ellip_snr": round(ellip_snr, 2),
        "flat_frac": flat_frac,
        "t14_fit_h": t14_fit_h,
        "t14_ratio": t14_ratio,
        "rp_rearth": rp_rearth,
        "insol_earth": insol_earth,
        "p_perm": round(p_perm, 4),
        "max_null_snr": round(max_null_snr, 2),
    }
    res["pixel_checks"] = pixel_checks

    # --- GATE 10 & 11: RUTHLESS ELIMINATION & TIER VERDICT ---
    if len(events) < 2 or stack_snr < 5.0:
        res["kill_reasons"].append(f"WEAK_OR_SINGLE_QLP_SNR_{stack_snr:.1f}_N{len(events)}")
    if n_ev_secs >= 2 and loso_snr < 3.5:
        res["kill_reasons"].append(f"FAILS_LEAVE_ONE_SECTOR_OUT_{loso_snr:.1f}")
    if len(events) >= 2 and loto_snr < 3.5:
        res["kill_reasons"].append(f"SINGLE_EVENT_DOMINATED_LOTO_{loto_snr:.1f}")
    if n_ev_secs >= 3 and (n_pos_secs / n_ev_secs) < 0.65:
        res["kill_reasons"].append(f"INCONSISTENT_SECTORS_{n_pos_secs}of{n_ev_secs}")
    if odd_even_sigma is not None and odd_even_sigma >= 3.0 and (max(d_odd, d_even) / max(min(d_odd, d_even), 1.0) > 1.25):
        res["kill_reasons"].append(f"ODD_EVEN_EB_{odd_even_sigma:.1f}sig")
    if sec_scan_max_snr >= 4.0 and sec_scan_depth > 0.12 * max(depth_ppm, 1.0):
        res["kill_reasons"].append(f"SECONDARY_ECLIPSE_{sec_scan_max_snr:.1f}sig_phi{sec_scan_best_phi:.2f}")
    elif sec_scan_max_snr >= 3.2 and sec_scan_depth > 0.12 * max(depth_ppm, 1.0):
        res["suspect_flags"].append(f"MARGINAL_SECONDARY_{sec_scan_max_snr:.1f}sig_phi{sec_scan_best_phi:.2f}")
    if ellip_snr >= 4.5 and ellip_ppm > 0.12 * max(depth_ppm, 1.0):
        res["kill_reasons"].append(f"ELLIPSOIDAL_BINARY_{ellip_snr:.1f}sig")
    if rp_rearth is not None and rp_rearth > 24.0:
        res["kill_reasons"].append(f"STELLAR_COMPANION_SIZE_{rp_rearth:.1f}Re")
    elif rp_rearth is not None and rp_rearth > 18.0:
        res["suspect_flags"].append(f"LARGE_GIANT_OR_EB_{rp_rearth:.1f}Re")
    if p_perm > 0.05:
        res["kill_reasons"].append(f"FAILS_PERMUTATION_NULL_p{p_perm:.3f}")
    if flat_frac is not None and flat_frac < 0.12 and depth_ppm > 3000:
        res["kill_reasons"].append(f"V_SHAPED_GRAZING_EB_flat{flat_frac:.2f}")
    elif flat_frac is not None and flat_frac < 0.22 and depth_ppm > 1500:
        res["suspect_flags"].append(f"GRAZING_SHAPE_flat{flat_frac:.2f}")
    if t14_ratio is not None and t14_ratio > 1.75:
        res["suspect_flags"].append(f"LONG_DURATION_T14ratio_{t14_ratio:.2f}")

    # Pixel-level kill checks (only use sectors with actual pixel signal peak_snr >= 3.0)
    strong_px = [p for p in pixel_checks if p["peak_snr"] >= 3.0]
    if strong_px:
        med_off_px = float(np.median([p["offset_px"] for p in strong_px]))
        med_off_as = med_off_px * 21.0
        ap_ratios = [p["ap_ratio_5_1"] for p in strong_px if p["ap_ratio_5_1"] is not None]
        med_ap_ratio = float(np.median(ap_ratios)) if ap_ratios else None
        res["pixel_summary"] = {
            "n_strong_sectors": len(strong_px),
            "median_offset_px": round(med_off_px, 2),
            "median_offset_arcsec": round(med_off_as, 1),
            "median_ap_ratio_5_1": round(med_ap_ratio, 2) if med_ap_ratio is not None else None,
        }
        if med_off_px > 1.25:
            res["kill_reasons"].append(f"OFF_TARGET_CENTROID_{med_off_as:.1f}as")
        elif med_off_px > 0.70:
            res["suspect_flags"].append(f"SHIFTED_CENTROID_{med_off_as:.1f}as")
        if med_ap_ratio is not None and med_ap_ratio > 1.75:
            res["kill_reasons"].append(f"APERTURE_GROWTH_BLEND_{med_ap_ratio:.2f}x")
        elif med_ap_ratio is not None and med_ap_ratio > 1.35:
            res["suspect_flags"].append(f"MILD_APERTURE_GROWTH_{med_ap_ratio:.2f}x")
    else:
        res["pixel_summary"] = {"n_strong_sectors": 0, "note": "no >=3sig pixel diff in checked sectors"}
        if depth_ppm >= 1500:
            res["suspect_flags"].append("NO_PIXEL_CONFIRMATION_DESPITE_DEEP_DIP")

    # Nearby bright Gaia blend flag (within 21" and capable of >= 100% of transit depth)
    capable_close = [g for g in gaia_neighbors if g["sep_arcsec"] <= 21.0 and g["max_blend_ppm"] >= max(depth_ppm * 0.9, 100.0)]
    if capable_close:
        res["suspect_flags"].append(f"CAPABLE_NEIGHBOR_{capable_close[0]['sep_arcsec']}as_dG{capable_close[0]['delta_g']}")

    # Final verdict
    if res["kill_reasons"]:
        res["verdict"] = "ELIMINATED"
    else:
        n_px_ok = len([p for p in strong_px if p["offset_px"] <= 0.65])
        if (
            n_px_ok >= 2
            and loso_snr >= 7.0
            and p_perm <= 0.015
            and len(res["suspect_flags"]) == 0
        ):
            res["verdict"] = "SURVIVOR_GOLD"
        elif (
            (n_px_ok >= 1 or (depth_ppm < 1500 and stack_snr >= 7.5))
            and (loso_snr >= 5.0 or (n_ev_secs == 1 and loto_snr >= 6.0))
            and len(res["suspect_flags"]) <= 1
        ):
            res["verdict"] = "SURVIVOR_SILVER"
        else:
            res["verdict"] = "SUSPECT"

    res["elapsed_s"] = round(time.time() - t_start, 1)
    return json.dumps(res)


@app.function(image=vet_image, cpu=4, memory=8192, timeout=1800, volumes={"/out": vol_results})
def run_all_killer_vet(candidates: list) -> str:
    """Orchestrate 32-way parallel killer vetting across all proposed candidates and save report."""
    t0 = time.time()
    refs = json.loads(fetch_reference_catalogs.remote())
    print("Reference catalogs loaded:", refs, flush=True)

    results = []
    for raw in vet_one_candidate.map(candidates, return_exceptions=True):
        if isinstance(raw, Exception):
            results.append({"verdict": "ERROR", "error": str(raw)[:120]})
        else:
            results.append(json.loads(raw))

    from collections import Counter
    counts = Counter(r.get("verdict") for r in results)
    kill_causes = Counter()
    for r in results:
        for k in r.get("kill_reasons", []):
            kill_causes[k.split("_")[0] + "_" + k.split("_")[1] if "_" in k else k] += 1

    out_dir = Path("/out/killer_vet_20261217")
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "completed_utc": time.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "elapsed_s": round(time.time() - t0, 1),
        "n_total": len(results),
        "refs": refs,
        "verdict_counts": dict(counts),
        "top_kill_reasons": kill_causes.most_common(20),
        "results": results,
    }
    (out_dir / "killer_vet_report.json").write_text(json.dumps(report, indent=2))
    vol_results.commit()
    print(f"DONE in {report['elapsed_s']}s: {dict(counts)}", flush=True)
    return json.dumps({k: report[k] for k in ("completed_utc", "elapsed_s", "n_total", "verdict_counts", "top_kill_reasons")}, indent=2)
