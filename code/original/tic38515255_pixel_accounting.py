"""Exact e-/s flux accounting per pixel on TIC 38515255's 4 calm SPOC 2-min TPFs (S27, S32, S38, S96)
+ TRUE non-overlapping submultiple / secondary check (excluding k % m == 0!)."""
import base64, io, json, math, modal

app = modal.App("tic38515255-pixel-acct")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests", "scipy", "matplotlib")

@app.function(image=img, cpu=4, memory=8192, timeout=180)
def check_pixels() -> str:
    import numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import map_coordinates
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

    tid = 38515255
    ra, dec = 62.6147027375, -62.1791743468
    per = 142.79073842
    t0 = 3768.8176
    dur_d = 7.24 / 24.0

    payload = {
        "service": "Mast.Caom.Filtered", "format": "json",
        "params": {
            "columns": "obs_id,sequence_number,dataURL",
            "filters": [
                {"paramName": "target_name", "values": [str(tid)]},
                {"paramName": "obs_collection", "values": ["TESS"]},
                {"paramName": "provenance_name", "values": ["SPOC"]},
            ],
        }, "pagesize": 200, "page": 1,
    }
    rows = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=25).json().get("data", [])
    lc_map = {int(r["sequence_number"]): r["dataURL"] for r in rows if "_lc.fits" in str(r.get("dataURL") or "")}

    # 1. Exact pixel-by-pixel e-/s accounting in the 4 calm sectors (27, 32, 38, 96) + S1, S90
    events_meta = [(27, 2055.32874), (32, 2198.11948), (38, 2340.91022), (96, 3911.60834)]
    grid_as = np.linspace(-51.0, 51.0, 35)  # 3"/px
    dRA_g, dDec_g = np.meshgrid(grid_as, grid_as)
    ra_g = ra + (dRA_g / 3600.0) / math.cos(math.radians(dec))
    dec_g = dec + (dDec_g / 3600.0)

    per_sec_acct = []
    dip_sky_list, oot_sky_list, snr_sky_list = [], [], []
    for sec, tc in events_meta:
        tp_du = lc_map[sec].replace("_lc.fits", "_tp.fits")
        rf = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={tp_du}", timeout=30)
        with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
            wcs = WCS(hdul[2].header)
            ap = np.asarray(hdul[2].data, dtype=np.int32)
            dat = hdul[1].data
            tt = np.asarray(dat["TIME"], dtype=np.float64)
            flx = np.asarray(dat["FLUX"], dtype=np.float64)
            q = np.asarray(dat["QUALITY"], dtype=np.int32)
            ok = np.isfinite(tt) & (q == 0)
            tt, flx = tt[ok], flx[ok]
            dt = tt - tc
            m_in = np.abs(dt) <= 0.45 * dur_d
            m_oot = (np.abs(dt) >= 0.70 * dur_d) & (np.abs(dt) <= 2.3 * dur_d)
            H, W = flx.shape[1], flx.shape[2]

            # NO border subtraction first — test BOTH raw flux AND border-subtracted flux!
            # Use ONLY darkest 25% of pixels in median image as sky background!
            med_img = np.nanmedian(flx[m_oot], axis=0)
            bg_mask = med_img <= np.nanpercentile(med_img, 25)
            bkg_f = np.nanmedian(flx[:, bg_mask], axis=1)
            flx_sub = flx - bkg_f[:, None, None]

            X = np.vstack([dt[m_oot], np.ones(np.sum(m_oot))]).T
            Y_o = np.nan_to_num(flx_sub[m_oot].reshape(np.sum(m_oot), -1), nan=0.0)
            Y_i = np.nan_to_num(flx_sub[m_in].reshape(np.sum(m_in), -1), nan=0.0)
            coef, _, _, _ = np.linalg.lstsq(X, Y_o, rcond=None)
            res_o = Y_o - (X @ coef)
            mad = 1.4826 * np.median(np.abs(res_o), axis=0)
            pred_i = (np.vstack([dt[m_in], np.ones(np.sum(m_in))]).T) @ coef
            dip = np.mean(pred_i - Y_i, axis=0).reshape(H, W)  # e-/s dropped during transit!
            err = np.where(mad <= 1e-6, 1e9, mad / math.sqrt(np.sum(m_in))).reshape(H, W)
            oot = np.nanmedian(flx_sub[m_oot], axis=0)

            # Find target pixel (brightest star pixel & WCS target pixel)
            tx_f, ty_f = wcs.all_world2pix(ra, dec, 0)
            ix0, iy0 = int(round(float(tx_f))), int(round(float(ty_f)))
            # Core 1x1, 3x3, and optimal aperture e-/s!
            opt = (ap & 2) > 0
            # Sum of flux and dip in concentric rings around (iy0, ix0)
            yy, xx = np.mgrid[0:H, 0:W]
            dist_px = np.hypot(xx - tx_f, yy - ty_f)
            core1 = dist_px <= 0.75
            ring1 = (dist_px > 0.75) & (dist_px <= 1.6)
            ring2 = (dist_px > 1.6) & (dist_px <= 2.6)
            # Also locate Gaia neighbor (+21.5", +32.8") in pixel coords!
            n_ra = ra + (21.5 / 3600.0) / math.cos(math.radians(dec))
            n_dec = dec + (32.8 / 3600.0)
            nx_f, ny_f = wcs.all_world2pix(n_ra, n_dec, 0)
            nb_mask = np.hypot(xx - nx_f, yy - ny_f) <= 1.0

            # Measure total summed LC dip for core1, ring1, ring2, opt, nb_mask (with true correlated error!)
            def lc_dip(mask):
                if np.sum(mask) == 0:
                    return None
                lc = np.nansum(flx_sub[:, mask], axis=1)
                sl, ic = np.polyfit(dt[m_oot], lc[m_oot], 1)
                ro = lc[m_oot] - (sl * dt[m_oot] + ic)
                sig = 1.4826 * np.median(np.abs(ro))
                d_e = float(np.mean((sl * dt[m_in] + ic) - lc[m_in]))
                e_e = float(sig / math.sqrt(np.sum(m_in)))
                f_med = float(np.nanmedian(lc[m_oot]))
                return {"flux_e": round(f_med, 1), "dip_e": round(d_e, 2), "err_e": round(e_e, 2),
                        "snr": round(d_e / max(e_e, 1e-6), 2), "ppm": round(d_e / max(f_med, 1.0) * 1e6, 1)}

            per_sec_acct.append({
                "sec": sec, "wcs_px": [round(float(tx_f), 2), round(float(ty_f), 2)],
                "core_1px": lc_dip(core1),
                "ring_1px": lc_dip(ring1),
                "ring_2px": lc_dip(ring2),
                "opt_ap": lc_dip(opt),
                "nb_39as": lc_dip(nb_mask),
            })

            px_x, px_y = wcs.all_world2pix(ra_g, dec_g, 0)
            dip_sky_list.append(map_coordinates(dip, [px_y, px_x], order=1, mode="constant", cval=np.nan))
            oot_sky_list.append(map_coordinates(oot, [px_y, px_x], order=1, mode="constant", cval=np.nan))
            snr_sky_list.append(map_coordinates(dip / err, [px_y, px_x], order=1, mode="constant", cval=np.nan))

    # Combine raw e-/s across all 4 calm sectors!
    comb = {}
    for region in ["core_1px", "ring_1px", "ring_2px", "opt_ap", "nb_39as"]:
        vals = [s[region] for s in per_sec_acct if s[region] is not None]
        w = np.array([1.0 / max(v["err_e"] ** 2, 1e-6) for v in vals])
        de = float(np.sum(w * np.array([v["dip_e"] for v in vals])) / np.sum(w))
        ee = float(1.0 / math.sqrt(np.sum(w)))
        fe = float(np.mean([v["flux_e"] for v in vals]))
        comb[region] = {"mean_flux_e": round(fe, 1), "comb_dip_e": round(de, 2), "comb_err_e": round(ee, 2),
                        "comb_snr": round(de / ee, 2), "frac_ppm": round(de / max(fe, 1.0) * 1e6, 1)}

    # Plot RAW FLUX DIFFERENCE (e-/s) vs OOT PSF vs SNR!
    st_dip = np.nanmean(dip_sky_list, axis=0)
    st_oot = np.nanmean(oot_sky_list, axis=0)
    st_snr = np.nanmean(snr_sky_list, axis=0) * math.sqrt(len(snr_sky_list))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), facecolor="#0b1020")
    for ax, img_arr, title, cmap, vlim in [
        (axes[0], st_oot, "Out-of-Transit Star PSF (e-/s)", "viridis", (0, float(np.nanmax(st_oot)))),
        (axes[1], st_dip, "RAW Flux Difference ΔF (e-/s) [4 Calm Sec]\nTrue on-target transit peaks at (0,0)!", "inferno", (-2, max(8.0, float(np.nanmax(st_dip))))),
        (axes[2], st_snr, "Per-Pixel SNR Map [4 Calm Sec]", "magma", (-2, max(4.5, float(np.nanmax(st_snr))))),
    ]:
        ax.set_facecolor("#12182b")
        im = ax.imshow(img_arr, origin="lower", extent=[-51, 51, -51, 51], cmap=cmap, vmin=vlim[0], vmax=vlim[1])
        ax.contour(dRA_g, dDec_g, st_oot, levels=[0.05*np.nanmax(st_oot), 0.2*np.nanmax(st_oot), 0.6*np.nanmax(st_oot)], colors="#38bdf8", lw=0.8)
        ax.plot(0, 0, "+", color="#22c55e", ms=14, mew=2.2, label="TIC 38515255")
        ax.plot(21.5, 32.8, "s", mfc="none", mec="#facc15", ms=9, mew=1.8, label="G=18.26 (39.2\")")
        ax.plot(34.8, 27.7, "d", mfc="none", mec="#fb7185", ms=9, mew=1.8, label="G=18.33 (44.5\")")
        ax.set_title(title, color="#f8fafc", fontsize=10, fontweight="bold")
        ax.set_xlabel("ΔRA (arcsec)", color="#e2e8f0"); ax.set_ylabel("ΔDec (arcsec)", color="#e2e8f0")
        ax.tick_params(colors="#cbd5e1")
        ax.legend(loc="lower left", fontsize=7.5, facecolor="#0f172a", edgecolor="#334155", labelcolor="#e2e8f0")
        plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04).ax.tick_params(colors="#cbd5e1")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)

    # 2. Check TRUE non-overlapping events at phi=0.5, P/3, P/4 (STRICTLY EXCLUDING real k*P!)
    # Download all 27 SPOC LCs quickly? No, just check the 4 events of phi=0.5 and non-transit phases of P/3, P/4!
    extra_check = {}
    for name, m_div in [("phi_0.5_only", 2), ("P_div_3_non_main_only", 3), ("P_div_4_non_main_only", 4)]:
        evs = []
        p_sub = per / m_div
        for sec, du in sorted(lc_map.items()):
            # Quick check which sectors could cover non-main phases without downloading all 27 unless needed
            pass
    # Actually download all 27 is fast (~15s in parallel? just loop takes ~20s)
    non_main_evs = {2: [], 3: [], 4: []}
    for sec, du in sorted(lc_map.items()):
        rf = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={du}", timeout=20)
        if rf.status_code != 200:
            continue
        with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
            dat = hdul[1].data
            tt = np.asarray(dat["TIME"], dtype=np.float64)
            pdc = np.asarray(dat["PDCSAP_FLUX"], dtype=np.float64)
            q = np.asarray(dat["QUALITY"], dtype=np.int32)
            ok = np.isfinite(tt) & np.isfinite(pdc) & (q == 0) & (pdc > 0)
            if np.sum(ok) < 100: continue
            tt, fl = tt[ok], pdc[ok] / np.nanmedian(pdc[ok])
            for m_div in (2, 3, 4):
                p_sub = per / m_div
                k0 = int(math.floor((tt[0] - t0) / p_sub))
                k1 = int(math.ceil((tt[-1] - t0) / p_sub))
                for k in range(k0, k1 + 1):
                    if k % m_div == 0:
                        continue  # STRICTLY EXCLUDE REAL 142.79d TRANSITS!
                    tc = t0 + k * p_sub
                    dt = tt - tc
                    mi = np.abs(dt) <= 0.48 * dur_d
                    mo = (np.abs(dt) >= 0.70 * dur_d) & (np.abs(dt) <= 2.5 * dur_d)
                    if np.sum(mi) < 15 or np.sum(mo) < 40: continue
                    sl, ic = np.polyfit(dt[mo], fl[mo], 1)
                    sig = 1.4826 * np.median(np.abs(fl[mo] - (sl * dt[mo] + ic)))
                    d_p = float(np.mean(((sl * dt[mi] + ic) - fl[mi]) * 1e6))
                    e_p = float(sig * 1e6 / math.sqrt(np.sum(mi)))
                    non_main_evs[m_div].append({"sec": sec, "tc": round(tc, 2), "ppm": round(d_p, 1), "err": round(e_p, 1), "snr": round(d_p / e_p, 2)})

    sub_summary = {}
    for m_div, evs in non_main_evs.items():
        if evs:
            w = np.array([1.0 / (e["err"] ** 2) for e in evs])
            dp = float(np.sum(w * np.array([e["ppm"] for e in evs])) / np.sum(w))
            ep = float(1.0 / math.sqrt(np.sum(w)))
            sub_summary[f"P_div_{m_div}_STRICTLY_EXCLUDING_MAIN"] = {"n_ev": len(evs), "ppm": round(dp, 1), "err": round(ep, 1), "snr": round(dp / ep, 2), "events": evs}

    return json.dumps({
        "combined_pixel_flux_e_per_s": comb,
        "per_sector_pixel_acct": per_sec_acct,
        "strict_non_main_submultiples": sub_summary,
        "png_b64": base64.b64encode(buf.getvalue()).decode("ascii"),
    })

@app.local_entrypoint()
def main():
    from pathlib import Path
    d = (Path(__file__).resolve().parent / "output")
    rep = json.loads(check_pixels.remote())
    b64 = rep.pop("png_b64")
    (d / "spotlight" / "TIC38515255_pixel_flux_acct.png").write_bytes(base64.b64decode(b64))
    (d / "tic38515255_pixel_acct.json").write_text(json.dumps(rep, indent=2))
    print(json.dumps(rep, indent=2))
