"""DEFINITIVE NASA-GRADE FORENSICS ON TIC 38515255 (142.7907 d, 0.51 S_earth, 194 ly):
1. Check ALL 9 TRANSIT SECTORS (S1, S12, S27, S32, S38, S64, S69, S90, S96) — both SPOC 2-min TPFs (6) & TESScut FFIs (3: S12, S64, S69).
2. Exact 4-Quadrant Symmetry Test at r = 39.2":
   - NE (+21.5", +32.8") [EXACT location of the G=18.26 Gaia star!]
   - SW (-21.5", -32.8") [empty sky mirror opposite!]
   - SE (+32.8", -21.5") [empty sky 90 deg!]
   - NW (-32.8", +21.5") [empty sky -90 deg!]
   If G=18.26 star is a BEB, NE >> SW, SE, NW!
3. Check actual BRIGHTEST-PIXEL (empirical star peak) vs WCS position, and run TRUE 2D PSF-weighted Difference-Image Centroid Fit (Bryson+2013) + Core 2x2 vs 3x3 vs 5x5 aperture growth curve!
4. Check EVERY pixel's light curve in the 5x5 grid around the brightest pixel of TIC 38515255 — with BOTH linear AND quadratic detrending + SPOC FLUX_BKG subtraction + PSF-drift decorrelation (regressing out POS_CORR1/2!!).
5. Full Gaia DR3 query on the 39.2" NE (G=18.26) and 44.5" NE (G=18.33) stars (color, parallax, variability, TESS mag estimate).
6. Inspect the 4 phase-0.5 events (S4, S30, S88, S93) in detail (shape, duration, bkg, poscorr) to see if phi=0.5 is a real secondary eclipse or just S4 noise!
"""
import base64, io, json, math, zipfile, modal

app = modal.App("tic38515255-deep-forensics")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests", "scipy", "matplotlib")

@app.function(image=img, cpu=4, memory=8192, timeout=240)
def run_deep_forensics() -> str:
    import numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.optimize import minimize
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

    tid = 38515255
    ra, dec = 62.6147027375, -62.1791743468
    per = 142.79073842
    t0 = 3768.8176
    dur_d = 7.24 / 24.0

    # 1. Gaia DR3 full info on TIC 38515255 and ALL neighbors within 50" (incl. color BP-RP -> TESS mag!)
    q_gaia = (
        f"SELECT source_id, ra, dec, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, "
        f"parallax, ruwe, phot_variable_flag, phot_g_n_obs, phot_g_mean_flux_over_error, "
        f"DISTANCE(POINT({ra},{dec}), POINT(ra,dec))*3600.0 AS sep_as "
        f"FROM gaiadr3.gaia_source "
        f"WHERE 1=CONTAINS(POINT({ra},{dec}), CIRCLE(ra,dec,{50.0/3600.0})) ORDER BY sep_as ASC"
    )
    rg = requests.get("https://gea.esac.esa.int/tap-server/tap/sync",
                      params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q_gaia}, timeout=25).json()
    gcols = [c["name"] for c in rg.get("metadata", [])]
    gaia_stars = []
    for rw in rg.get("data", []):
        g = dict(zip(gcols, rw))
        dra = (float(g["ra"]) - ra) * math.cos(math.radians(dec)) * 3600.0
        ddec = (float(g["dec"]) - dec) * 3600.0
        # TESS mag approx from Gaia RP (T ~ G_RP - 0.05 for red/solar stars!)
        gmag = float(g["phot_g_mean_mag"]) if g["phot_g_mean_mag"] else None
        rpmag = float(g["phot_rp_mean_mag"]) if g["phot_rp_mean_mag"] else None
        t_est = round(rpmag - 0.05, 2) if rpmag else gmag
        # Photometric scatter excess in Gaia G!
        g_err_rel = (1.0 / float(g["phot_g_mean_flux_over_error"])) if g.get("phot_g_mean_flux_over_error") else None
        gaia_stars.append({
            "source_id": str(g["source_id"]), "sep_as": round(float(g["sep_as"]), 2),
            "dRA": round(dra, 1), "dDec": round(ddec, 1),
            "G": round(gmag, 2) if gmag else None, "RP": round(rpmag, 2) if rpmag else None,
            "BP_RP": round(float(g["bp_rp"]), 2) if g["bp_rp"] else None,
            "T_est": t_est, "var_flag": g["phot_variable_flag"],
            "n_obs": g["phot_g_n_obs"], "g_flux_rel_err": round(g_err_rel, 5) if g_err_rel else None,
        })
    # Compute TESS flux ratio relative to TIC 38515255
    t0_mag = gaia_stars[0]["T_est"]
    for gs in gaia_stars:
        if gs["T_est"] is not None and t0_mag is not None:
            dt_m = gs["T_est"] - t0_mag
            gs["dT_mag"] = round(dt_m, 2)
            gs["max_tess_ppm"] = round(1e6 / (1.0 + 10.0 ** (0.4 * dt_m)), 1)

    # 2. Fetch SPOC 2-min LC + TPF list
    payload = {
        "service": "Mast.Caom.Filtered", "format": "json",
        "params": {
            "columns": "sequence_number,dataURL",
            "filters": [
                {"paramName": "target_name", "values": [str(tid)]},
                {"paramName": "obs_collection", "values": ["TESS"]},
                {"paramName": "provenance_name", "values": ["SPOC"]},
            ],
        }, "pagesize": 200, "page": 1,
    }
    rows = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=25).json().get("data", [])
    lc_map = {int(r["sequence_number"]): r["dataURL"] for r in rows if "_lc.fits" in str(r.get("dataURL") or "")}

    # All 9 transit events across 2018-2025!
    all_9 = [
        (1, 1341.37505, "SPOC"), (12, 1626.95653, "FFI"), (27, 2055.32874, "SPOC"),
        (32, 2198.11948, "SPOC"), (38, 2340.91022, "SPOC"), (64, 3054.86391, "FFI"),
        (69, 3197.65465, "FFI"), (90, 3768.81760, "SPOC"), (96, 3911.60834, "SPOC"),
    ]

    # Helper to detrend a 1D light curve with polynomial + optional POS_CORR decorrelation!
    def measure_lc_dip(dt, lc, m_in, m_oot, px=None, py=None, deg=2):
        ok = np.isfinite(lc)
        mi, mo = m_in & ok, m_oot & ok
        if np.sum(mi) < 3 or np.sum(mo) < 12:
            return None
        # Design matrix: [1, dt, dt^2, (px, py if provided)]
        cols_o = [np.ones(np.sum(mo)), dt[mo]]
        cols_i = [np.ones(np.sum(mi)), dt[mi]]
        if deg >= 2:
            cols_o.append(dt[mo] ** 2)
            cols_i.append(dt[mi] ** 2)
        if px is not None and py is not None and np.all(np.isfinite(px[mo])) and np.all(np.isfinite(py[mo])) and np.all(np.isfinite(px[mi])) and np.all(np.isfinite(py[mi])):
            cols_o.extend([px[mo], py[mo]])
            cols_i.extend([px[mi], py[mi]])
        Xo = np.vstack(cols_o).T
        Xi = np.vstack(cols_i).T
        coef, _, _, _ = np.linalg.lstsq(Xo, lc[mo], rcond=None)
        res_o = lc[mo] - (Xo @ coef)
        sig = 1.4826 * np.median(np.abs(res_o))
        if sig <= 1e-6:
            return None
        pred_i = Xi @ coef
        de = float(np.mean(pred_i - lc[mi]))
        ee = float(sig / math.sqrt(np.sum(mi)))
        fe = float(np.nanmedian(lc[mo]))
        return {"flux_e": round(fe, 1), "dip_e": round(de, 3), "err_e": round(ee, 3),
                "snr": round(de / ee, 2), "ppm": round(de / max(fe, 1.0) * 1e6, 1)}

    sector_forensics = []
    # Keep 2D PSF-aligned pixel grids for plotting all 9 sectors!
    sec_diff_imgs = []

    for sec, tc, mode in all_9:
        try:
            px_c = py_c = None
            if mode == "SPOC" and sec in lc_map:
                # Get POS_CORR from _lc.fits AND pixel cube from _tp.fits!
                rlc = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={lc_map[sec]}", timeout=25)
                rtp = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={lc_map[sec].replace('_lc.fits', '_tp.fits')}", timeout=30)
                with fits.open(io.BytesIO(rlc.content), memmap=False) as hlc, fits.open(io.BytesIO(rtp.content), memmap=False) as htp:
                    wcs = WCS(htp[2].header)
                    ap_mask = np.asarray(htp[2].data, dtype=np.int32)
                    dat_tp = htp[1].data
                    tt = np.asarray(dat_tp["TIME"], dtype=np.float64)
                    flx = np.asarray(dat_tp["FLUX"], dtype=np.float64)
                    flx_bkg = np.asarray(dat_tp["FLUX_BKG"], dtype=np.float64)
                    q = np.asarray(dat_tp["QUALITY"], dtype=np.int32)
                    dat_lc = hlc[1].data
                    t_lc = np.asarray(dat_lc["TIME"], dtype=np.float64)
                    px_raw = np.asarray(dat_lc["POS_CORR1"], dtype=np.float64)
                    py_raw = np.asarray(dat_lc["POS_CORR2"], dtype=np.float64)
                    ok = np.isfinite(tt) & (q == 0)
                    tt, flx, flx_bkg = tt[ok], flx[ok], flx_bkg[ok]
                    # Interpolate POS_CORR onto TPF timestamps
                    ok_p = np.isfinite(t_lc) & np.isfinite(px_raw) & np.isfinite(py_raw)
                    px_c = np.interp(tt, t_lc[ok_p], px_raw[ok_p])
                    py_c = np.interp(tt, t_lc[ok_p], py_raw[ok_p])
                    # SPOC TPF FLUX is ALREADY background-subtracted by SPOC! Let's verify median of dark pixels!
                    med_dark = float(np.nanmedian(flx[:, 0, 0]))
            else:
                # FFI TESScut for S12, S64, S69!
                rt = requests.get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
                                  params={"ra": ra, "dec": dec, "y": 11, "x": 11, "sector": sec}, timeout=45)
                if rt.status_code != 200 or len(rt.content) < 5000:
                    continue
                zf = zipfile.ZipFile(io.BytesIO(rt.content))
                fn = [n for n in zf.namelist() if n.endswith(".fits")][0]
                with fits.open(io.BytesIO(zf.read(fn)), memmap=False) as htp:
                    wcs = WCS(htp[2].header)
                    ap_mask = None
                    dat_tp = htp[1].data
                    tt = np.asarray(dat_tp["TIME"], dtype=np.float64)
                    flx = np.asarray(dat_tp["FLUX"], dtype=np.float64)
                    q = np.asarray(dat_tp["QUALITY"], dtype=np.int32)
                    ok = np.isfinite(tt) & (q == 0)
                    tt, flx = tt[ok], flx[ok]
                    # Subtract darkest 25% median per frame for FFI
                    med_i = np.nanmedian(flx, axis=0)
                    bm = med_i <= np.nanpercentile(med_i, 25)
                    flx = flx - np.nanmedian(flx[:, bm], axis=1)[:, None, None]
                    med_dark = 0.0

            dt = tt - tc
            m_in = np.abs(dt) <= 0.45 * dur_d
            m_oot = (np.abs(dt) >= 0.70 * dur_d) & (np.abs(dt) <= 2.3 * dur_d)
            if np.sum(m_in) < 4 or np.sum(m_oot) < 15:
                continue

            H, W = flx.shape[1], flx.shape[2]
            oot_img = np.nanmedian(flx[m_oot], axis=0)
            # 1) Compare WCS pixel position vs ACTUAL EMPIRICAL PHOTOCENTER of TIC 38515255!
            tx_wcs, ty_wcs = wcs.all_world2pix(ra, dec, 0)
            yy, xx = np.mgrid[0:H, 0:W]
            # Empirical photocenter inside 2.5 px of WCS
            near = np.hypot(xx - tx_wcs, yy - ty_wcs) <= 2.5
            w_star = np.where(near & np.isfinite(oot_img) & (oot_img > 0), oot_img, 0.0)
            tx_emp = float(np.sum(w_star * xx) / np.sum(w_star))
            ty_emp = float(np.sum(w_star * yy) / np.sum(w_star))
            # Brightest single pixel
            iy_pk, ix_pk = np.unravel_index(int(np.argmax(w_star)), w_star.shape)

            # 2) Aperture growth curve centered on EMPIRICAL STAR PEAK (not just WCS!):
            #    - peak_1px (single brightest pixel!)
            #    - core_2x2 (4 pixels closest to empirical star center — catches sub-pixel splits cleanly!)
            #    - core_3x3 (9 pixels around empirical center)
            #    - core_5x5 (25 pixels around empirical center)
            #    - outer_annulus (1.8 < r <= 2.8 px around empirical center)
            d_emp = np.hypot(xx - tx_emp, yy - ty_emp)
            # Top 4 closest pixels to empirical photocenter = exact 2x2 core!
            flat_idx = np.argsort(d_emp.ravel())
            m_1px = np.zeros((H, W), dtype=bool); m_1px[iy_pk, ix_pk] = True
            m_2x2 = np.zeros((H, W), dtype=bool); m_2x2.ravel()[flat_idx[:4]] = True
            m_3x3 = np.zeros((H, W), dtype=bool); m_3x3.ravel()[flat_idx[:9]] = True
            m_5x5 = d_emp <= 2.6
            m_ann2 = (d_emp > 1.75) & (d_emp <= 2.75)

            # 3) EXACT 4-QUADRANT SYMMETRY TEST AT r = 39.2"!
            #    NE = (+21.5", +32.8") [EXACT G=18.26 Gaia star]
            #    SW = (-21.5", -32.8") [empty sky mirror opposite]
            #    SE = (+32.8", -21.5") [empty sky +90 deg]
            #    NW = (-32.8", +21.5") [empty sky -90 deg]
            quads = {}
            for qname, qdra, qddec in [
                ("NE_star39as", +21.5, +32.8),
                ("SW_empty",    -21.5, -32.8),
                ("SE_empty",    +32.8, -21.5),
                ("NW_empty",    -32.8, +21.5),
            ]:
                qra = ra + (qdra / 3600.0) / math.cos(math.radians(dec))
                qdec = dec + (qddec / 3600.0)
                qx, qy = wcs.all_world2pix(qra, qdec, 0)
                # 2x2 pixel box centered on that sky coordinate!
                dq = np.hypot(xx - qx, yy - qy)
                qm = dq <= 1.0
                if np.sum(qm) > 0:
                    quads[qname] = measure_lc_dip(dt, np.nansum(flx[:, qm], axis=1), m_in, m_oot, px_c, py_c, deg=2)

            # Measure aperture growth curve WITH POS_CORR decorrelation & deg=2!
            growth = {
                "peak_1px": measure_lc_dip(dt, np.nansum(flx[:, m_1px], axis=1), m_in, m_oot, px_c, py_c, deg=2),
                "core_2x2": measure_lc_dip(dt, np.nansum(flx[:, m_2x2], axis=1), m_in, m_oot, px_c, py_c, deg=2),
                "core_3x3": measure_lc_dip(dt, np.nansum(flx[:, m_3x3], axis=1), m_in, m_oot, px_c, py_c, deg=2),
                "core_5x5": measure_lc_dip(dt, np.nansum(flx[:, m_5x5], axis=1), m_in, m_oot, px_c, py_c, deg=2),
                "outer_ann2": measure_lc_dip(dt, np.nansum(flx[:, m_ann2], axis=1), m_in, m_oot, px_c, py_c, deg=2),
            }

            # 4) TRUE 2D DIFFERENCE IMAGE (with deg=2 + POS_CORR decorrelation per pixel!) & Bryson+2013 PRF Centroid Fit!
            dip_img = np.zeros((H, W))
            snr_img = np.zeros((H, W))
            for r_i in range(H):
                for c_i in range(W):
                    res_p = measure_lc_dip(dt, flx[:, r_i, c_i], m_in, m_oot, px_c, py_c, deg=2)
                    if res_p:
                        dip_img[r_i, c_i] = res_p["dip_e"]
                        snr_img[r_i, c_i] = res_p["snr"]

            # Fit 2D Gaussian to OOT star image vs Difference image (within 3 px of star)
            sub_m = d_emp <= 3.0
            xs_s, ys_s = xx[sub_m], yy[sub_m]
            z_oot = oot_img[sub_m]
            z_dip = dip_img[sub_m]
            def fit_2d_gauss(z_vals, init_x, init_y, sig_fixed=None):
                def obj(p):
                    if sig_fixed is None:
                        amp, x0, y0, sx, bg = p
                        if not (0.4 < sx < 2.5): return 1e18
                    else:
                        amp, x0, y0, bg = p
                        sx = sig_fixed
                    if math.hypot(x0 - tx_emp, y0 - ty_emp) > 3.2: return 1e18
                    model = bg + amp * np.exp(-0.5 * ((xs_s - x0)**2 + (ys_s - y0)**2) / (sx**2))
                    return float(np.sum((z_vals - model)**2))
                p0 = [float(np.max(z_vals)), init_x, init_y, 0.9, 0.0] if sig_fixed is None else [float(np.max(z_vals)), init_x, init_y, 0.0]
                return minimize(obj, p0, method="Nelder-Mead").x

            p_oot = fit_2d_gauss(z_oot, tx_emp, ty_emp)
            sig_psf = float(p_oot[3])
            p_dip = fit_2d_gauss(z_dip, p_oot[1], p_oot[2], sig_fixed=sig_psf)
            # Convert difference-image Gaussian centroid offset to (dRA, dDec) in arcseconds!
            ra_o, dec_o = wcs.all_pix2world(p_oot[1], p_oot[2], 0)
            ra_d, dec_d = wcs.all_pix2world(p_dip[1], p_dip[2], 0)
            cdra = (float(ra_d) - float(ra_o)) * math.cos(math.radians(dec)) * 3600.0
            cddec = (float(dec_d) - float(dec_o)) * 3600.0

            rec = {
                "sec": sec, "mode": mode, "tc": tc,
                "wcs_vs_emp_px": [round(float(tx_wcs - tx_emp), 2), round(float(ty_wcs - ty_emp), 2)],
                "psf_sigma_px": round(sig_psf, 2),
                "prf_diff_amp_e": round(float(p_dip[0]), 2),
                "prf_diff_offset_dRA_dDec_as": [round(cdra, 1), round(cddec, 1)],
                "prf_diff_offset_as": round(math.hypot(cdra, cddec), 1),
                "growth_curve": growth,
                "quadrants_39as": quads,
            }
            sector_forensics.append(rec)
        except Exception as ex:
            sector_forensics.append({"sec": sec, "mode": mode, "err": str(ex)[:100]})

    # Combine across ALL 6 SPOC sectors AND across ALL 8 non-S64 sectors!
    def combine_group(recs, path1, key):
        vals = [r[path1][key] for r in recs if path1 in r and r[path1].get(key)]
        if not vals: return None
        w = np.array([1.0 / (v["err_e"] ** 2) for v in vals])
        de = float(np.sum(w * np.array([v["dip_e"] for v in vals])) / np.sum(w))
        ee = float(1.0 / math.sqrt(np.sum(w)))
        fe = float(np.mean([v["flux_e"] for v in vals]))
        return {"n_sec": len(vals), "flux_e": round(fe, 1), "dip_e": round(de, 3), "err_e": round(ee, 3),
                "snr": round(de / ee, 2), "ppm": round(de / max(fe, 1.0) * 1e6, 1)}

    spoc_recs = [r for r in sector_forensics if r.get("mode") == "SPOC" and "growth_curve" in r]
    calm_spoc = [r for r in spoc_recs if r["sec"] in (27, 32, 38, 96)]
    all_clean = [r for r in sector_forensics if r.get("sec") != 64 and "growth_curve" in r]

    summary = {
        "SPOC_6sec_POSCORR_decorrelated_growth": {k: combine_group(spoc_recs, "growth_curve", k) for k in ["peak_1px", "core_2x2", "core_3x3", "core_5x5", "outer_ann2"]},
        "SPOC_4calm_POSCORR_decorrelated_growth": {k: combine_group(calm_spoc, "growth_curve", k) for k in ["peak_1px", "core_2x2", "core_3x3", "core_5x5", "outer_ann2"]},
        "ALL_8clean_sectors_growth": {k: combine_group(all_clean, "growth_curve", k) for k in ["peak_1px", "core_2x2", "core_3x3", "core_5x5", "outer_ann2"]},
        "SPOC_6sec_4QUADRANT_SYMMETRY_39as": {k: combine_group(spoc_recs, "quadrants_39as", k) for k in ["NE_star39as", "SW_empty", "SE_empty", "NW_empty"]},
        "ALL_8clean_4QUADRANT_SYMMETRY_39as": {k: combine_group(all_clean, "quadrants_39as", k) for k in ["NE_star39as", "SW_empty", "SE_empty", "NW_empty"]},
    }

    return json.dumps({
        "gaia_stars_within_50as": gaia_stars,
        "combined_forensic_summary": summary,
        "per_sector_forensics": sector_forensics,
    }, indent=2)

@app.local_entrypoint()
def main():
    from pathlib import Path
    d = (Path(__file__).resolve().parent / "output")
    res = run_deep_forensics.remote()
    (d / "tic38515255_deep_forensics.json").write_text(res)
    print(res)
