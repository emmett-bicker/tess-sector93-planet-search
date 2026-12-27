"""THE SMOKING GUN TEST ON TIC 38515255:
1. Check RAW (un-background-subtracted!) core_1px, ring_1px, ring_2px, bg_mask in SPOC TPF (S27, S32, S38, S96).
2. Download a wide 25x25 (8.7' x 8.7') TESScut FFI cutout for S27, S32, S38, S96 to see if ANY star
   within 4 arcminutes is a bright 142.7907-day eclipsing binary leaking PSF wings or column bleed into TIC 38515255!
"""
import io, json, math, zipfile, modal

app = modal.App("tic38515255-smoking-gun")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests")

@app.function(image=img, cpu=2, memory=4096, timeout=120)
def find_smoking_gun() -> str:
    import numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS

    tid = 38515255
    ra, dec = 62.6147027375, -62.1791743468
    dur_d = 7.24 / 24.0
    events_meta = [(27, 2055.32874), (32, 2198.11948), (38, 2340.91022), (96, 3911.60834)]

    # 1. Check RAW (NO bkg subtraction!) vs bkg-subtracted in SPOC TPFs for S27, S32, S38, S96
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

    raw_tpf_check = []
    for sec, tc in events_meta:
        tp_du = lc_map[sec].replace("_lc.fits", "_tp.fits")
        rf = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={tp_du}", timeout=30)
        with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
            wcs = WCS(hdul[2].header)
            dat = hdul[1].data
            tt = np.asarray(dat["TIME"], dtype=np.float64)
            flx = np.asarray(dat["FLUX"], dtype=np.float64)
            flx_bkg = np.asarray(dat["FLUX_BKG"], dtype=np.float64)
            q = np.asarray(dat["QUALITY"], dtype=np.int32)
            ok = np.isfinite(tt) & (q == 0)
            tt, flx, flx_bkg = tt[ok], flx[ok], flx_bkg[ok]
            dt = tt - tc
            m_in = np.abs(dt) <= 0.45 * dur_d
            m_oot = (np.abs(dt) >= 0.70 * dur_d) & (np.abs(dt) <= 2.3 * dur_d)
            H, W = flx.shape[1], flx.shape[2]
            tx_f, ty_f = wcs.all_world2pix(ra, dec, 0)
            yy, xx = np.mgrid[0:H, 0:W]
            dist_px = np.hypot(xx - tx_f, yy - ty_f)
            med_img = np.nanmedian(flx[m_oot], axis=0)
            bg_m = med_img <= np.nanpercentile(med_img, 25)

            def raw_dip_per_px(arr3d, mask):
                lc = np.nanmean(arr3d[:, mask], axis=1)
                sl, ic = np.polyfit(dt[m_oot], lc[m_oot], 1)
                ro = lc[m_oot] - (sl * dt[m_oot] + ic)
                sig = 1.4826 * np.median(np.abs(ro))
                d_e = float(np.mean((sl * dt[m_in] + ic) - lc[m_in]))
                e_e = float(sig / math.sqrt(np.sum(m_in)))
                return {"n_px": int(np.sum(mask)), "dip_e_per_px": round(d_e, 3), "err": round(e_e, 3), "snr": round(d_e / max(e_e, 1e-6), 2)}

            raw_tpf_check.append({
                "sec": sec,
                "RAW_core_1px": raw_dip_per_px(flx, dist_px <= 0.75),
                "RAW_ring_1px": raw_dip_per_px(flx, (dist_px > 0.75) & (dist_px <= 1.6)),
                "RAW_ring_2px": raw_dip_per_px(flx, (dist_px > 1.6) & (dist_px <= 2.6)),
                "RAW_bg_25pct": raw_dip_per_px(flx, bg_m),
                "SPOC_FLUX_BKG_at_core": raw_dip_per_px(flx_bkg, dist_px <= 0.75),
            })

    # 2. Wide 25x25 TESScut on Sector 38 (highest SNR=6.86!) and Sector 96 (SNR=4.31!) to find ANY bright EB within 4 arcmin!
    wide_hits = []
    for sec, tc in [(38, 2340.91022), (96, 3911.60834), (27, 2055.32874)]:
        r = requests.get(
            "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
            params={"ra": ra, "dec": dec, "y": 25, "x": 25, "sector": sec},
            timeout=45,
        )
        if r.status_code != 200 or len(r.content) < 5000:
            wide_hits.append({"sec": sec, "http": r.status_code})
            continue
        zf = zipfile.ZipFile(io.BytesIO(r.content))
        fn = [n for n in zf.namelist() if n.endswith(".fits")][0]
        with fits.open(io.BytesIO(zf.read(fn)), memmap=False) as hdul:
            wcs = WCS(hdul[2].header)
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
            X = np.vstack([dt[m_oot], np.ones(np.sum(m_oot))]).T
            Y_o = np.nan_to_num(flx[m_oot].reshape(np.sum(m_oot), -1), nan=0.0)
            Y_i = np.nan_to_num(flx[m_in].reshape(np.sum(m_in), -1), nan=0.0)
            coef, _, _, _ = np.linalg.lstsq(X, Y_o, rcond=None)
            mad = 1.4826 * np.median(np.abs(Y_o - (X @ coef)), axis=0)
            dip = np.mean(((np.vstack([dt[m_in], np.ones(np.sum(m_in))]).T) @ coef) - Y_i, axis=0).reshape(H, W)
            err = np.where(mad <= 1e-6, 1e9, mad / math.sqrt(np.sum(m_in))).reshape(H, W)
            snr = dip / err
            oot = np.nanmedian(flx[m_oot], axis=0)
            # Top 5 biggest flux drops (dip in e-/s!) AND top 5 highest SNR pixels across the entire 25x25 field!
            top_dip = []
            for idx in np.argsort(dip.ravel())[::-1][:8]:
                yy, xx = divmod(int(idx), W)
                r_sky, d_sky = wcs.all_pix2world(xx, yy, 0)
                dra = (float(r_sky) - ra) * math.cos(math.radians(dec)) * 3600.0
                ddec = (float(d_sky) - dec) * 3600.0
                top_dip.append({
                    "px": [xx, yy], "dRA_as": round(dra, 1), "dDec_as": round(ddec, 1),
                    "sep_as": round(math.hypot(dra, ddec), 1),
                    "oot_e": round(float(oot[yy, xx]), 1),
                    "dip_e": round(float(dip[yy, xx]), 2),
                    "snr": round(float(snr[yy, xx]), 2),
                    "frac_pct": round(float(dip[yy, xx] / max(oot[yy, xx], 1.0) * 100.0), 3),
                })
            wide_hits.append({"sec": sec, "top_flux_drop_pixels_in_25x25": top_dip})

    return json.dumps({"raw_tpf_check": raw_tpf_check, "wide_25x25_field_search": wide_hits}, indent=2)

@app.local_entrypoint()
def main():
    print(find_smoking_gun.remote())
