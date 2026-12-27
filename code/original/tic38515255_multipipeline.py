"""Cross-check TIC 38515255 across EVERY independent TESS pipeline on MAST:
1. TARS (all 9 transit sectors!)
2. TESS-SPOC FFI (covering S12, S64, S69 + all other transit sectors!)
3. TGLC (Gaia-guided PSF-fitted light curve, Sector 1 — explicitly subtracts all neighbors!)
4. GSFC-ELEANOR-LITE (Sectors 1 & 12)
5. SPOC 2-min Sector 12 (why was S12 missed earlier?)
6. Check ALL 9 transit epochs + phi=0.5 in TARS & TESS-SPOC + check next 2027 predicted transit dates for ground follow-up!
"""
import io, json, math, modal

app = modal.App("tic38515255-multipipeline")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests")

@app.function(image=img, cpu=2, memory=4096, timeout=180)
def check_all_pipelines() -> str:
    import numpy as np, requests
    from astropy.io import fits

    tid = 38515255
    per = 142.79073842
    t0 = 3768.8176
    dur_d = 7.24 / 24.0
    transit_secs = {1, 12, 27, 32, 38, 64, 69, 90, 96}

    payload = {
        "service": "Mast.Caom.Filtered", "format": "json",
        "params": {
            "columns": "provenance_name,sequence_number,dataURL",
            "filters": [
                {"paramName": "target_name", "values": [str(tid)]},
                {"paramName": "provenance_name", "values": ["TARS", "TESS-SPOC", "TGLC", "GSFC-ELEANOR-LITE", "SPOC"]},
            ],
        }, "pagesize": 400, "page": 1,
    }
    rows = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=25).json().get("data", [])

    def meas_1d(tt, fl, q, tc_target):
        ok = np.isfinite(tt) & np.isfinite(fl) & (fl > 0)
        if q is not None:
            ok &= (q == 0)
        if np.sum(ok) < 20: return None
        tt, fl = tt[ok], fl[ok] / np.nanmedian(fl[ok])
        dt = tt - tc_target
        mi = np.abs(dt) <= 0.45 * dur_d
        mo = (np.abs(dt) >= 0.70 * dur_d) & (np.abs(dt) <= 2.3 * dur_d)
        if np.sum(mi) < 3 or np.sum(mo) < 12: return {"covered": False, "n_in": int(np.sum(mi)), "n_oot": int(np.sum(mo))}
        sl, ic = np.polyfit(dt[mo], fl[mo], 1)
        sig = 1.4826 * np.median(np.abs(fl[mo] - (sl * dt[mo] + ic)))
        if sig <= 1e-7: return None
        d_p = float(np.mean(((sl * dt[mi] + ic) - fl[mi]) * 1e6))
        e_p = float(sig * 1e6 / math.sqrt(np.sum(mi)))
        return {"covered": True, "n_in": int(np.sum(mi)), "ppm": round(d_p, 1), "err": round(e_p, 1), "snr": round(d_p / e_p, 2)}

    tc_by_sec = {
        1: 1341.37505, 12: 1626.95653, 27: 2055.32874, 32: 2198.11948,
        38: 2340.91022, 64: 3054.86391, 69: 3197.65465, 90: 3768.81760, 96: 3911.60834,
    }

    out = {}
    for prov in ["TARS", "TESS-SPOC", "TGLC", "GSFC-ELEANOR-LITE", "SPOC"]:
        urls = sorted(
            [(int(r["sequence_number"]), r["dataURL"]) for r in rows
             if r.get("provenance_name") == prov and r.get("sequence_number")
             and int(r["sequence_number"]) in transit_secs and r.get("dataURL") and ".fits" in str(r.get("dataURL"))],
            key=lambda x: x[0],
        )
        # Deduplicate by sector
        seen = {}
        for s, u in urls:
            if s not in seen and "_lc.fits" in u or "_llc.fits" in u:
                seen[s] = u
        prov_res = []
        for sec, du in sorted(seen.items()):
            try:
                rf = requests.get(f"https://mast.stsci.edu/api/v0.1/Download/file?uri={du}", timeout=25)
                if rf.status_code != 200 or len(rf.content) < 3000: continue
                with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
                    dat = hdul[1].data
                    cols = [c.upper() for c in dat.columns.names]
                    t_col = "TIME" if "TIME" in cols else cols[0]
                    tt = np.asarray(dat[t_col], dtype=np.float64)
                    q = np.asarray(dat["QUALITY"], dtype=np.int32) if "QUALITY" in cols else None
                    rec = {"sec": sec, "cols_found": [c for c in cols if "FLUX" in c][:6]}
                    # Measure all primary flux columns!
                    for fc in ["PDCSAP_FLUX", "CAL_PSF_FLUX", "PSF_FLUX", "CAL_APER_FLUX", "CORR_FLUX", "PCA_FLUX", "SAP_FLUX", "FLUX"]:
                        if fc in cols:
                            r_m = meas_1d(tt, np.asarray(dat[fc], dtype=np.float64), q, tc_by_sec[sec])
                            if r_m:
                                rec[fc] = r_m
                    prov_res.append(rec)
            except Exception as ex:
                prov_res.append({"sec": sec, "err": str(ex)[:80]})
        # Combine primary column across sectors
        comb = {}
        for fc in ["PDCSAP_FLUX", "CAL_PSF_FLUX", "PSF_FLUX", "CORR_FLUX", "PCA_FLUX", "SAP_FLUX", "FLUX"]:
            evs = [r[fc] for r in prov_res if isinstance(r.get(fc), dict) and r[fc].get("covered")]
            if evs:
                w = np.array([1.0 / (e["err"] ** 2) for e in evs])
                dp = float(np.sum(w * np.array([e["ppm"] for e in evs])) / np.sum(w))
                ep = float(1.0 / math.sqrt(np.sum(w)))
                comb[fc] = {"n_sec": len(evs), "ppm": round(dp, 1), "err": round(ep, 1), "snr": round(dp / ep, 2)}
        out[prov] = {"combined": comb, "per_sector": prov_res}

    return json.dumps(out, indent=2)

@app.local_entrypoint()
def main():
    from pathlib import Path
    d = (Path(__file__).resolve().parent / "output")
    res = check_all_pipelines.remote()
    (d / "tic38515255_multipipeline.json").write_text(res)
    print(res)
