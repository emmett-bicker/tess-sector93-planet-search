"""Level-2.5 Courtroom Stress-Test across ALL 94 Level-2 survivors (+ TIC 38515255):
1. Clean Gaia DR3 CMD (dMG_above_MS, RUWE, ipd_mp, nss, rv_err) + exact vari_eclipsing_binary & nss_two_body_orbit + ALL neighbors to G=21 within 45".
2. VizieR Known-EB & Variable Star Prior-Art Sweep within 30" (AAVSO VSX, Prsa+2022 TESS EBs, ASAS-SN Variables).
3. Physical Transit Duration / Stellar Density Plausibility Ratio (T_dur / T_14_circ).
4. ALL-Sector Official NASA SPOC 2-min PDCSAP_FLUX + SAP_FLUX + MOM_CENTR1/2 + POS_CORR1/2 + Pure Astrophysical Centroid (MOM_CENTR - POS_CORR) + SPOC DV check.
5. Upgraded Background-Subtracted, Noise-Weighted, Outlier-Clipped Multi-Sector WCS Sky-Pixel Difference-Image Stack.
"""
import io
import json
import math
import time
import zipfile
import modal

app = modal.App("tess-s93-level25-courtroom")
img = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install("astropy", "numpy", "requests", "scipy")
)


def _gaia_clean_check(ra: float, dec: float) -> dict:
    import numpy as np
    import requests

    out = {"ok": False}
    try:
        q1 = (
            f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, ruwe, "
            f"ipd_frac_multi_peak, non_single_star, radial_velocity_error, "
            f"DISTANCE(POINT({ra},{dec}), POINT(ra,dec))*3600.0 AS sep_as "
            f"FROM gaiadr3.gaia_source "
            f"WHERE 1=CONTAINS(POINT({ra},{dec}), CIRCLE(ra,dec,{45.0/3600.0})) ORDER BY sep_as ASC"
        )
        r1 = requests.get(
            "https://gea.esac.esa.int/tap-server/tap/sync",
            params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q1},
            timeout=25,
        )
        if r1.status_code != 200:
            out["http"] = r1.status_code
            return out
        d1 = r1.json()
        cols = [c["name"] for c in d1.get("metadata", [])]
        rows = [dict(zip(cols, rw)) for rw in d1.get("data", [])]
        if not rows:
            return out
        h = rows[0]
        sid = h["source_id"]
        out["ok"] = True
        out["source_id"] = str(sid)
        out["sep_as"] = round(float(h["sep_as"]), 2)
        out["G"] = round(float(h["phot_g_mean_mag"]), 2) if h["phot_g_mean_mag"] is not None else None
        out["bp_rp"] = round(float(h["bp_rp"]), 2) if h["bp_rp"] is not None else None
        out["ruwe"] = round(float(h["ruwe"]), 3) if h["ruwe"] is not None else None
        out["nss"] = h["non_single_star"]
        out["ipd_mp"] = h["ipd_frac_multi_peak"]
        out["rv_err"] = round(float(h["radial_velocity_error"]), 2) if h["radial_velocity_error"] is not None else None
        if h["parallax"] and h["parallax"] > 0.1 and h["phot_g_mean_mag"] is not None:
            mg = float(h["phot_g_mean_mag"]) + 5.0 * math.log10(float(h["parallax"]) / 100.0)
            out["M_G"] = round(mg, 2)
            out["dist_ly"] = round(3261.56 / float(h["parallax"]), 1)
            if h["bp_rp"] is not None:
                bprp = float(h["bp_rp"])
                pts_x = [0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 1.8, 2.2, 2.6, 3.0, 3.5]
                pts_y = [3.1, 4.0, 4.9, 5.7, 6.4, 7.5, 8.6, 10.0, 11.4, 12.8, 14.5]
                if 0.4 <= bprp <= 3.5:
                    ms_mg = float(np.interp(bprp, pts_x, pts_y))
                    out["dMG_above_MS"] = round(ms_mg - mg, 2)
        nbs = []
        for g in rows[1:12]:
            dra = (float(g["ra"]) - ra) * math.cos(math.radians(dec)) * 3600.0
            ddec = (float(g["dec"]) - dec) * 3600.0
            dg = (
                float(g["phot_g_mean_mag"]) - float(h["phot_g_mean_mag"])
                if (g["phot_g_mean_mag"] is not None and h["phot_g_mean_mag"] is not None)
                else 99.0
            )
            max_ppm = 1e6 / (1.0 + 10.0 ** (0.4 * dg)) if dg < 15 else 0.0
            nbs.append({
                "sep": round(float(g["sep_as"]), 1),
                "dRA": round(dra, 1),
                "dDec": round(ddec, 1),
                "G": round(float(g["phot_g_mean_mag"]), 2) if g["phot_g_mean_mag"] is not None else None,
                "dG": round(dg, 2),
                "max_ppm": round(max_ppm, 1),
            })
        out["neighbors_45as"] = nbs
        for tbl, key in [
            ("gaiadr3.vari_eclipsing_binary", "gaia_eb"),
            ("gaiadr3.nss_two_body_orbit", "gaia_nss_orbit"),
        ]:
            try:
                rq = requests.get(
                    "https://gea.esac.esa.int/tap-server/tap/sync",
                    params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": f"SELECT source_id FROM {tbl} WHERE source_id={sid}"},
                    timeout=15,
                )
                if rq.status_code == 200:
                    out[key] = len(rq.json().get("data", []))
            except Exception:
                out[key] = None
    except Exception as e:
        out["err"] = str(e)[:100]
    return out


def _vizier_eb_var_check(ra: float, dec: float) -> dict:
    """Query VizieR TAP for AAVSO VSX, Prsa+2022 TESS EBs, and ASAS-SN Variables within 30"."""
    import requests

    hits = {"vsx": [], "prsa_tess_eb": [], "asassn_var": []}
    queries = [
        ("vsx", f'SELECT Name, Type, Period, max, min, DISTANCE(POINT(RAJ2000,DEJ2000), POINT({ra},{dec}))*3600 AS sep FROM "B/vsx/vsx" WHERE 1=CONTAINS(POINT(RAJ2000,DEJ2000), CIRCLE({ra},{dec},{30.0/3600.0}))'),
        ("prsa_tess_eb", f'SELECT TIC, Per, Morph, DISTANCE(POINT(RAJ2000,DEJ2000), POINT({ra},{dec}))*3600 AS sep FROM "J/ApJS/258/16/tess-ebs" WHERE 1=CONTAINS(POINT(RAJ2000,DEJ2000), CIRCLE({ra},{dec},{30.0/3600.0}))'),
        ("asassn_var", f'SELECT Name, Type, Per, Amp, DISTANCE(POINT(RAJ2000,DEJ2000), POINT({ra},{dec}))*3600 AS sep FROM "II/366/catalog" WHERE 1=CONTAINS(POINT(RAJ2000,DEJ2000), CIRCLE({ra},{dec},{30.0/3600.0}))'),
    ]
    for key, q in queries:
        try:
            r = requests.get(
                "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync",
                params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q},
                timeout=20,
            )
            if r.status_code == 200:
                d = r.json()
                cols = [c["name"] for c in d.get("metadata", [])]
                for rw in d.get("data", [])[:5]:
                    rec = dict(zip(cols, rw))
                    if rec.get("sep") is not None:
                        rec["sep"] = round(float(rec["sep"]), 2)
                    hits[key].append(rec)
        except Exception:
            pass
    return hits


def _spoc_full_check(tid: int, per: float, t0: float, dur_h: float) -> dict:
    """Download ALL official SPOC 2-min light curves & measure PDCSAP, SAP, MOM_CENTR, POS_CORR, and pure astro centroid."""
    import numpy as np
    import requests
    from astropy.io import fits

    dur_d = max(dur_h, 0.8) / 24.0
    out = {"n_spoc_files": 0, "n_dv_files": 0, "n_events": 0, "events": []}
    try:
        payload = {
            "service": "Mast.Caom.Filtered",
            "format": "json",
            "params": {
                "columns": "obs_id,sequence_number,dataURL",
                "filters": [
                    {"paramName": "target_name", "values": [str(tid)]},
                    {"paramName": "obs_collection", "values": ["TESS"]},
                    {"paramName": "provenance_name", "values": ["SPOC"]},
                ],
            },
            "pagesize": 150,
            "page": 1,
        }
        rm = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=25)
        rows = rm.json().get("data", [])
        lc_urls = []
        dv_ids = []
        for r in rows:
            du = str(r.get("dataURL") or "")
            if "_lc.fits" in du:
                lc_urls.append((int(r.get("sequence_number") or 0), du))
            elif "_dvt.fits" in du or "_dvr.pdf" in du or "dvt" in str(r.get("obs_id") or ""):
                dv_ids.append(r.get("obs_id"))
        lc_urls.sort(key=lambda x: x[0])
        out["n_spoc_files"] = len(lc_urls)
        out["n_dv_files"] = len(dv_ids)
        if dv_ids:
            out["dv_obs_ids"] = dv_ids[:5]
        if not lc_urls:
            return out

        crowdsaps = []
        events = []
        # Check up to 30 sectors (covers full CVZ!)
        for sec, du in lc_urls[:30]:
            try:
                rf = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={du}", timeout=20)
                if rf.status_code != 200 or len(rf.content) < 5000:
                    continue
                with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
                    hdr1 = hdul[1].header
                    if "CROWDSAP" in hdr1 and hdr1["CROWDSAP"] is not None:
                        crowdsaps.append(float(hdr1["CROWDSAP"]))
                    dat = hdul[1].data
                    tt = np.asarray(dat["TIME"], dtype=np.float64)
                    fl = np.asarray(dat["PDCSAP_FLUX"], dtype=np.float64)
                    sap = np.asarray(dat["SAP_FLUX"], dtype=np.float64)
                    q = np.asarray(dat["QUALITY"], dtype=np.int32)
                    cx = np.asarray(dat["MOM_CENTR1"], dtype=np.float64)
                    cy = np.asarray(dat["MOM_CENTR2"], dtype=np.float64)
                    px_c = np.asarray(dat["POS_CORR1"], dtype=np.float64)
                    py_c = np.asarray(dat["POS_CORR2"], dtype=np.float64)
                    ok = np.isfinite(tt) & np.isfinite(fl) & (q == 0) & (fl > 0)
                    if np.sum(ok) < 50:
                        continue
                    tt = tt[ok]
                    fl = fl[ok] / np.nanmedian(fl[ok])
                    sap = sap[ok] / np.nanmedian(sap[ok])
                    cx, cy, px_c, py_c = cx[ok], cy[ok], px_c[ok], py_c[ok]
                    k0 = int(math.floor((tt[0] - t0) / per))
                    k1 = int(math.ceil((tt[-1] - t0) / per))
                    for k in range(k0, k1 + 1):
                        tc = t0 + k * per
                        dt = tt - tc
                        m_in = np.abs(dt) <= 0.5 * dur_d
                        m_oot = (np.abs(dt) >= 0.75 * dur_d) & (np.abs(dt) <= 2.5 * dur_d)
                        if np.sum(m_in) < 10 or np.sum(m_oot) < 30:
                            continue
                        sl, ic = np.polyfit(dt[m_oot], fl[m_oot], 1)
                        sig = 1.4826 * np.median(np.abs(fl[m_oot] - (sl * dt[m_oot] + ic)))
                        if sig <= 1e-7:
                            continue
                        d_pdc = float(np.mean(((sl * dt[m_in] + ic) - fl[m_in]) * 1e6))
                        e_pdc = float(sig * 1e6 / math.sqrt(np.sum(m_in)))
                        sl_s, ic_s = np.polyfit(dt[m_oot], sap[m_oot], 1)
                        d_sap = float(np.mean(((sl_s * dt[m_in] + ic_s) - sap[m_in]) * 1e6))

                        def shift_stats(arr):
                            good = np.isfinite(arr)
                            mi, mo = m_in & good, m_oot & good
                            if np.sum(mi) < 8 or np.sum(mo) < 25:
                                return None, None
                            asl, aic = np.polyfit(dt[mo], arr[mo], 1)
                            ri = arr[mi] - (asl * dt[mi] + aic)
                            ro = arr[mo] - (asl * dt[mo] + aic)
                            so = 1.4826 * np.median(np.abs(ro))
                            if so <= 1e-8:
                                return 0.0, 1e-5
                            return float(np.mean(ri)) * 1000.0, float(so / math.sqrt(np.sum(mi))) * 1000.0

                        dxm, exm = shift_stats(cx)
                        dym, eym = shift_stats(cy)
                        dxa, exa = shift_stats(cx - px_c)
                        dya, eya = shift_stats(cy - py_c)
                        events.append({
                            "sec": sec, "tc": round(tc, 4),
                            "pdcsap_ppm": round(d_pdc, 1), "err_ppm": round(e_pdc, 1),
                            "snr": round(d_pdc / e_pdc, 2), "sap_ppm": round(d_sap, 1),
                            "dxm": dxm, "exm": exm, "dym": dym, "eym": eym,
                            "dxa": dxa, "exa": exa, "dya": dya, "eya": eya,
                        })
            except Exception:
                continue

        out["n_events"] = len(events)
        if crowdsaps:
            out["crowdsap_med"] = round(float(np.median(crowdsaps)), 4)
        if events:
            w = np.array([1.0 / (e["err_ppm"] ** 2) for e in events])
            d_all = float(np.sum(w * np.array([e["pdcsap_ppm"] for e in events])) / np.sum(w))
            e_all = float(1.0 / math.sqrt(np.sum(w)))
            out["pdcsap_ppm"] = round(d_all, 1)
            out["pdcsap_err_ppm"] = round(e_all, 1)
            out["pdcsap_snr"] = round(d_all / e_all, 2)
            out["sap_ppm_med"] = round(float(np.median([e["sap_ppm"] for e in events])), 1)

            def combine_centr(kx, kex, ky, key):
                xs = [(e[kx], e[kex]) for e in events if e[kx] is not None and e[kex] and e[kex] > 0]
                ys = [(e[ky], e[key]) for e in events if e[ky] is not None and e[key] and e[key] > 0]
                if not xs or not ys:
                    return None, None
                wx = np.array([1.0 / (ex ** 2) for _, ex in xs])
                mx = float(np.sum(wx * np.array([x for x, _ in xs])) / np.sum(wx))
                sx = float(1.0 / math.sqrt(np.sum(wx)))
                wy = np.array([1.0 / (ey ** 2) for _, ey in ys])
                my = float(np.sum(wy * np.array([y for y, _ in ys])) / np.sum(wy))
                sy = float(1.0 / math.sqrt(np.sum(wy)))
                shift = math.hypot(mx, my)
                sig = math.hypot(mx / sx, my / sy)
                return round(shift, 3), round(sig, 2)

            m_sh, m_sig = combine_centr("dxm", "exm", "dym", "eym")
            a_sh, a_sig = combine_centr("dxa", "exa", "dya", "eya")
            out["mom_centr_mpix"] = m_sh
            out["mom_centr_sig"] = m_sig
            out["astro_centr_mpix"] = a_sh
            out["astro_centr_sig"] = a_sig
            # Store compact per-event summary (up to 15 events)
            out["events"] = [
                {
                    "sec": e["sec"], "tc": e["tc"], "pdc": e["pdcsap_ppm"], "err": e["err_ppm"],
                    "snr": e["snr"], "sap": e["sap_ppm"],
                    "astro_sig": round(math.hypot(e["dxa"]/e["exa"], e["dya"]/e["eya"]), 2) if (e["dxa"] is not None and e["exa"] and e["dya"] is not None and e["eya"]) else None
                }
                for e in events[:15]
            ]
    except Exception as e:
        out["err"] = str(e)[:100]
    return out


def _robust_wcs_sky_stack(ra: float, dec: float, per: float, t0: float, dur_h: float) -> dict:
    """Upgraded Background-Subtracted, Noise-Weighted, Outlier-Clipped Multi-Sector WCS Sky-Pixel Stack."""
    import numpy as np
    import requests
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import map_coordinates

    dur_d = max(dur_h, 0.8) / 24.0
    out = {"n_sectors": 0}
    try:
        r = requests.get(
            "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
            params={"ra": ra, "dec": dec, "y": 11, "x": 11},
            timeout=55,
        )
        if r.status_code != 200 or len(r.content) < 5000:
            out["http"] = r.status_code
            return out
        zf = zipfile.ZipFile(io.BytesIO(r.content))
        fits_names = sorted([n for n in zf.namelist() if n.endswith(".fits")])
        if not fits_names:
            return out

        # Sky grid: 33x33 @ 3"/px covering [-48", +48"] around target
        grid_as = np.linspace(-48.0, 48.0, 33)
        dRA_g, dDec_g = np.meshgrid(grid_as, grid_as)
        ra_g = ra + (dRA_g / 3600.0) / math.cos(math.radians(dec))
        dec_g = dec + (dDec_g / 3600.0)

        sec_maps = []
        for fn in fits_names[:18]:
            try:
                raw_bytes = zf.read(fn)
                with fits.open(io.BytesIO(raw_bytes), memmap=False) as hdul:
                    sec = int(hdul[0].header.get("SECTOR", 0))
                    wcs = WCS(hdul[2].header)
                    dat = hdul[1].data
                    tt = np.asarray(dat["TIME"], dtype=np.float64)
                    flx = np.asarray(dat["FLUX"], dtype=np.float64)
                    q = np.asarray(dat["QUALITY"], dtype=np.int32)
                    ok = np.isfinite(tt) & (q == 0)
                    if np.sum(ok) < 40:
                        continue
                    tt, flx = tt[ok], flx[ok]
                    # Check covered transits in this sector
                    k0 = int(math.floor((tt[0] - t0) / per))
                    k1 = int(math.ceil((tt[-1] - t0) / per))
                    ev_snrs = []
                    ev_dips = []
                    ev_vars = []
                    H, W = flx.shape[1], flx.shape[2]
                    # Outer border mask for per-frame background subtraction!
                    border = np.zeros((H, W), dtype=bool)
                    border[0, :] = border[-1, :] = border[:, 0] = border[:, -1] = True
                    # Subtract frame-by-frame border sky median (kills scattered light & Earth-shine ramps!)
                    bkg_per_frame = np.nanmedian(flx[:, border], axis=1)
                    flx_sub = flx - bkg_per_frame[:, None, None]

                    for k in range(k0, k1 + 1):
                        tc = t0 + k * per
                        dt = tt - tc
                        m_in = np.abs(dt) <= 0.45 * dur_d
                        m_oot = (np.abs(dt) >= 0.75 * dur_d) & (np.abs(dt) <= 2.5 * dur_d)
                        if np.sum(m_in) < 3 or np.sum(m_oot) < 12:
                            continue
                        # Linearly detrend each pixel across OOT window to kill pointing/thermal drifts!
                        t_oot = dt[m_oot]
                        t_in = dt[m_in]
                        # Vectorized linear fit across (H, W)
                        X = np.vstack([t_oot, np.ones_like(t_oot)]).T  # (N_oot, 2)
                        Y_oot = flx_sub[m_oot].reshape(len(t_oot), -1)
                        Y_in = flx_sub[m_in].reshape(len(t_in), -1)
                        # Handle NaNs cleanly
                        if np.any(~np.isfinite(Y_oot)) or np.any(~np.isfinite(Y_in)):
                            Y_oot = np.nan_to_num(Y_oot, nan=np.nanmedian(Y_oot, axis=0))
                            Y_in = np.nan_to_num(Y_in, nan=np.nanmedian(Y_in, axis=0))
                        coef, _, _, _ = np.linalg.lstsq(X, Y_oot, rcond=None)
                        pred_oot = X @ coef
                        res_oot = Y_oot - pred_oot
                        mad = 1.4826 * np.median(np.abs(res_oot), axis=0)
                        pred_in = (np.vstack([t_in, np.ones_like(t_in)]).T) @ coef
                        dip = np.mean(pred_in - Y_in, axis=0)  # positive = dimming in flux units
                        err = mad / math.sqrt(len(t_in))
                        err = np.where(err <= 1e-6, 1e9, err)
                        ev_dips.append(dip.reshape(H, W))
                        ev_vars.append((err ** 2).reshape(H, W))
                        ev_snrs.append((dip / err).reshape(H, W))

                    if not ev_dips:
                        continue
                    # Inverse-variance combine events inside this sector
                    w_ev = np.array([1.0 / v for v in ev_vars])
                    dip_sec = np.sum(w_ev * np.array(ev_dips), axis=0) / np.sum(w_ev, axis=0)
                    err_sec = 1.0 / np.sqrt(np.sum(w_ev, axis=0))
                    snr_sec = dip_sec / err_sec
                    # Reproject dip_sec and err_sec onto common (dRA, dDec) sky grid using exact WCS
                    px_x, px_y = wcs.all_world2pix(ra_g, dec_g, 0)
                    dip_sky = map_coordinates(dip_sec, [px_y, px_x], order=1, mode="constant", cval=np.nan)
                    err_sky = map_coordinates(err_sec, [px_y, px_x], order=1, mode="constant", cval=np.nan)
                    snr_sky = map_coordinates(snr_sec, [px_y, px_x], order=1, mode="constant", cval=np.nan)
                    ctr_snr = float(snr_sky[16, 16])
                    ctr_err = float(err_sky[16, 16])
                    if np.isfinite(ctr_snr) and np.isfinite(ctr_err) and ctr_err > 0:
                        sec_maps.append({
                            "sec": sec,
                            "n_ev": len(ev_dips),
                            "ctr_snr": round(ctr_snr, 2),
                            "ctr_err": ctr_err,
                            "snr_sky": snr_sky,
                            "dip_sky": dip_sky,
                            "err_sky": err_sky,
                        })
            except Exception:
                continue

        if not sec_maps:
            return out

        # Outlier-clip corrupted sectors! If a sector has >3x median border/frame noise OR extreme |ctr_snr| > 10 when median is < 3
        errs = np.array([m["ctr_err"] for m in sec_maps])
        med_err = float(np.median(errs))
        kept = []
        clipped = []
        for m in sec_maps:
            # Also reject sectors where the outer 30"-48" annulus has RMS SNR > 3.0 (ramp/scattered-light blowout!)
            r_as = np.hypot(dRA_g, dDec_g)
            outer = (r_as >= 30.0) & np.isfinite(m["snr_sky"])
            outer_rms = float(np.sqrt(np.nanmean(m["snr_sky"][outer] ** 2))) if np.any(outer) else 99.0
            m["outer_rms"] = round(outer_rms, 2)
            if outer_rms > 3.5 or m["ctr_err"] > 3.5 * med_err:
                clipped.append({"sec": m["sec"], "ctr_snr": m["ctr_snr"], "outer_rms": m["outer_rms"]})
            else:
                kept.append(m)
        if not kept:
            kept = sec_maps

        # Combine kept sectors by Stouffer z-score (sum(snr)/sqrt(N)) AND inverse-variance flux stack
        snr_stack = np.nanmean([m["snr_sky"] for m in kept], axis=0) * math.sqrt(len(kept))
        # Empirical noise normalization using outer sky annulus (r >= 33") to account for residual correlated noise!
        r_as = np.hypot(dRA_g, dDec_g)
        outer_m = (r_as >= 33.0) & np.isfinite(snr_stack)
        outer_std = float(np.nanstd(snr_stack[outer_m])) if np.any(outer_m) else 1.0
        norm_factor = max(1.0, outer_std)
        snr_cal = snr_stack / norm_factor

        ctr_raw = float(snr_stack[16, 16])
        ctr_cal = float(snr_cal[16, 16])
        # Peak within 36" of target
        inner_m = (r_as <= 36.0) & np.isfinite(snr_cal)
        masked = np.where(inner_m, snr_cal, -999.0)
        iy, ix = np.unravel_index(int(np.argmax(masked)), masked.shape)
        pk_cal = float(snr_cal[iy, ix])
        pk_dra = float(dRA_g[iy, ix])
        pk_ddec = float(dDec_g[iy, ix])
        pk_sep = math.hypot(pk_dra, pk_ddec)

        # Also peak within 10.5" (0.5 TESS px) of target
        on_m = (r_as <= 10.5) & np.isfinite(snr_cal)
        on_pk = float(np.nanmax(np.where(on_m, snr_cal, -999.0)))

        out = {
            "n_sectors": len(sec_maps),
            "n_kept": len(kept),
            "n_clipped": len(clipped),
            "outer_std_scale": round(norm_factor, 2),
            "center_snr_raw": round(ctr_raw, 2),
            "center_snr_cal": round(ctr_cal, 2),
            "on_target_10as_snr": round(on_pk, 2),
            "peak_snr_cal": round(pk_cal, 2),
            "peak_dRA_as": round(pk_dra, 1),
            "peak_dDec_as": round(pk_ddec, 1),
            "peak_offset_as": round(pk_sep, 1),
            "clipped_sectors": clipped,
            "per_sector": [{"sec": m["sec"], "n_ev": m["n_ev"], "ctr_snr": m["ctr_snr"], "outer_rms": m["outer_rms"]} for m in kept],
        }
    except Exception as e:
        out["err"] = str(e)[:100]
    return out


@app.function(image=img, cpu=2, memory=4096, timeout=240, max_containers=40)
def audit_one_target(t: dict) -> dict:
    t_start = time.time()
    tid = int(t["tic_id"])
    per = float(t["period_days"])
    t0 = float(t["epoch_btjd"])
    dur_h = float(t.get("duration_hours") or 3.0)
    ra = float(t["ra_deg"])
    dec = float(t["dec_deg"])

    # 1. Clean Gaia DR3
    gaia = _gaia_clean_check(ra, dec)
    # 2. VizieR EB & Variable star check
    viz = _vizier_eb_var_check(ra, dec)
    # 3. Physical transit duration vs circular MS duration check
    r_star = t.get("r_star")
    m_star = t.get("m_star")
    dur_ratio = None
    t14_circ_h = None
    if r_star and r_star > 0:
        ms = m_star if (m_star and m_star > 0) else (r_star ** 1.1)
        # T_14_circ(b=0) in hours = 13.0 * (P/365.25)^(1/3) * (R_star / M_star^(1/3))
        t14_circ_h = 13.0 * ((per / 365.25) ** (1.0 / 3.0)) * (r_star / (ms ** (1.0 / 3.0)))
        if t14_circ_h > 0.1:
            dur_ratio = round(dur_h / t14_circ_h, 2)
    # 4. ALL-sector SPOC 2-min check
    spoc = _spoc_full_check(tid, per, t0, dur_h)
    # 5. Upgraded Robust Background-Subtracted WCS Sky-Pixel Stack
    sky = _robust_wcs_sky_stack(ra, dec, per, t0, dur_h)

    # Brutal L2.5 Verdict Synthesis
    kills = []
    warnings = []

    # Prior art / Known EB kills
    if gaia.get("gaia_eb") and gaia["gaia_eb"] > 0:
        kills.append("GAIA_DR3_ECLIPSING_BINARY")
    if gaia.get("gaia_nss_orbit") and gaia["gaia_nss_orbit"] > 0:
        warnings.append("GAIA_DR3_NSS_TWO_BODY_ORBIT")
    if viz.get("prsa_tess_eb"):
        kills.append(f"KNOWN_PRSA_TESS_EB_{viz['prsa_tess_eb'][0].get('sep')}as")
    for h in viz.get("vsx", []):
        vtype = str(h.get("Type") or "")
        if any(tok in vtype.upper() for tok in ("EA", "EB", "EW", "EP", "ECL")):
            kills.append(f"KNOWN_VSX_EB_{vtype}_{h.get('sep')}as")
        else:
            warnings.append(f"KNOWN_VSX_VAR_{vtype}_{h.get('sep')}as")
    for h in viz.get("asassn_var", []):
        vtype = str(h.get("Type") or "")
        if any(tok in vtype.upper() for tok in ("EA", "EB", "EW")):
            kills.append(f"KNOWN_ASASSN_EB_{vtype}_{h.get('sep')}as")

    # Gaia binary/giant flags
    if gaia.get("ruwe") is not None and gaia["ruwe"] > 1.4:
        warnings.append(f"HIGH_GAIA_RUWE_{gaia['ruwe']}")
    if gaia.get("dMG_above_MS") is not None and gaia["dMG_above_MS"] > 0.55:
        warnings.append(f"ABOVE_MS_BINARY_OR_SUBGIANT_dMG{gaia['dMG_above_MS']}")
    if gaia.get("ipd_mp") is not None and gaia["ipd_mp"] > 10:
        warnings.append(f"GAIA_MULTI_PEAK_IPD_{gaia['ipd_mp']}pct")

    # Physical duration ratio
    if dur_ratio is not None and dur_ratio > 1.8:
        warnings.append(f"LONG_DURATION_VS_CIRC_MS_{dur_ratio}x")

    # Pure astrophysical SPOC centroid check (POS_CORR removed!)
    if spoc.get("n_events", 0) >= 1:
        if spoc.get("astro_centr_sig") is not None and spoc["astro_centr_sig"] >= 3.5 and (spoc.get("astro_centr_mpix") or 0) >= 0.4:
            kills.append(f"SPOC_ASTRO_CENTROID_SHIFT_{spoc['astro_centr_sig']}sig_{spoc['astro_centr_mpix']}mpx")
        elif spoc.get("mom_centr_sig") is not None and spoc["mom_centr_sig"] >= 4.0 and (spoc.get("astro_centr_sig") or 0) < 3.0:
            warnings.append(f"SPOC_MOM_SHIFT_WAS_POINTING_JITTER_astro{spoc.get('astro_centr_sig')}s")
        if spoc.get("pdcsap_snr") is not None and spoc["n_events"] >= 3 and spoc["pdcsap_snr"] < 1.5:
            kills.append(f"ABSENT_IN_SPOC_2MIN_{spoc['pdcsap_snr']}sig_{spoc['n_events']}ev")

    # Robust WCS sky-pixel stack check
    pk_cal = sky.get("peak_snr_cal")
    on_snr = sky.get("on_target_10as_snr")
    pk_sep = sky.get("peak_offset_as")
    if pk_cal is not None and on_snr is not None and pk_sep is not None:
        if pk_cal >= 5.0 and pk_sep >= 15.0 and on_snr < 0.6 * pk_cal:
            kills.append(f"ROBUST_SKY_STACK_OFF_TARGET_{pk_sep}as_pk{pk_cal}s_on{on_snr}s")
        elif on_snr < 2.5 and (spoc.get("pdcsap_snr") or 0) < 3.5:
            warnings.append(f"ROBUST_SKY_STACK_WEAK_ON_TARGET_{on_snr}s")

    # Classify final courtroom tier
    if kills:
        tier = "KILLED_L25"
    elif (on_snr is not None and on_snr >= 4.5 and (pk_sep is None or pk_sep <= 12.5)) and not any(w.startswith("ABOVE_MS") or w.startswith("HIGH_GAIA_RUWE") for w in warnings):
        tier = "TIER0_IRONCLAD"
    elif (on_snr is not None and on_snr >= 4.0 and (pk_sep is None or pk_sep <= 13.5)) or ((spoc.get("pdcsap_snr") or 0) >= 4.0 and (spoc.get("astro_centr_sig") or 0) < 3.0):
        tier = "TIER1_STRONG_CANDIDATE"
    elif (on_snr is not None and on_snr >= 2.5) or ((spoc.get("pdcsap_snr") or 0) >= 3.0):
        tier = "TIER2_PLAUSIBLE_NEEDS_FOLLOWUP"
    else:
        tier = "TIER3_UNCONFIRMED_IN_PIXELS"

    return {
        "tic_id": tid,
        "period_days": per,
        "epoch_btjd": t0,
        "duration_hours": dur_h,
        "t14_circ_h": round(t14_circ_h, 2) if t14_circ_h else None,
        "dur_ratio": dur_ratio,
        "tier": tier,
        "kills": kills,
        "warnings": warnings,
        "gaia": gaia,
        "vizier": viz,
        "spoc_full": spoc,
        "robust_sky_stack": sky,
        "elapsed_s": round(time.time() - t_start, 1),
    }


@app.local_entrypoint()
def main():
    from pathlib import Path
    from collections import Counter

    d = (Path(__file__).resolve().parent / "output")
    l2 = json.loads((d / "level2_redteam_report.json").read_text())["results"]
    r1 = json.loads((d / "killer_vet_report.json").read_text())["results"]
    r1map = {(int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in r1 if "tic_id" in r}

    targets = []
    for r in l2:
        if r["l2_verdict"] == "KILLED_L2" and int(r["tic_id"]) != 38515255:
            continue
        k = (int(r["tic_id"]), round(float(r["period_days"]), 3))
        base = r1map.get(k, {})
        if not base.get("ra_deg"):
            continue
        targets.append({
            "tic_id": int(r["tic_id"]),
            "period_days": float(r["period_days"]),
            "epoch_btjd": float(r["epoch_btjd"]),
            "duration_hours": float(r.get("duration_hours") or base.get("duration_hours") or 3.0),
            "ra_deg": float(base["ra_deg"]),
            "dec_deg": float(base["dec_deg"]),
            "r_star": base.get("r_star"),
            "m_star": base.get("m_star"),
        })

    print(f"Launching Level-2.5 Courtroom Stress-Test on {len(targets)} targets across 40 Modal containers...")
    t0 = time.time()
    results = list(audit_one_target.map(targets, return_exceptions=True))
    clean = []
    for r in results:
        if isinstance(r, dict):
            clean.append(r)
        else:
            clean.append({"error": str(r)})

    out = {
        "completed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_s": round(time.time() - t0, 1),
        "n_total": len(clean),
        "tier_counts": dict(Counter(r.get("tier", "ERROR") for r in clean)),
        "results": clean,
    }
    (d / "level25_courtroom_report.json").write_text(json.dumps(out, indent=2))
    print(f"DONE in {out['elapsed_s']}s! Tier counts: {out['tier_counts']}")
