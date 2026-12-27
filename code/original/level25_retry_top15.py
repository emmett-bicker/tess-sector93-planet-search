"""Gentle 6-container TESScut retry for the 15 highest-value timed-out targets (multi-planets, SPOC small worlds, cool worlds)."""
import json, modal
from pathlib import Path

app = modal.App("tess-s93-level25-retry15")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests", "scipy")

@app.function(image=img, cpu=2, memory=4096, timeout=180, max_containers=6)
def retry_one(t: dict) -> dict:
    # Call with longer timeout by patching requests inside or calling directly
    import io, math, zipfile, numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import map_coordinates

    ra, dec, per, t0, dur_h = t["ra_deg"], t["dec_deg"], t["period_days"], t["epoch_btjd"], t["duration_hours"]
    dur_d = max(dur_h, 0.8) / 24.0
    out = {"tic_id": t["tic_id"], "period_days": per, "n_sectors": 0}
    try:
        r = requests.get(
            "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
            params={"ra": ra, "dec": dec, "y": 11, "x": 11},
            timeout=110,
        )
        if r.status_code != 200 or len(r.content) < 5000:
            out["http"] = r.status_code
            return out
        zf = zipfile.ZipFile(io.BytesIO(r.content))
        fits_names = sorted([n for n in zf.namelist() if n.endswith(".fits")])
        grid_as = np.linspace(-48.0, 48.0, 33)
        dRA_g, dDec_g = np.meshgrid(grid_as, grid_as)
        ra_g = ra + (dRA_g / 3600.0) / math.cos(math.radians(dec))
        dec_g = dec + (dDec_g / 3600.0)
        sec_maps = []
        for fn in fits_names[:18]:
            try:
                with fits.open(io.BytesIO(zf.read(fn)), memmap=False) as hdul:
                    sec = int(hdul[0].header.get("SECTOR", 0))
                    wcs = WCS(hdul[2].header)
                    dat = hdul[1].data
                    tt = np.asarray(dat["TIME"], dtype=np.float64)
                    flx = np.asarray(dat["FLUX"], dtype=np.float64)
                    q = np.asarray(dat["QUALITY"], dtype=np.int32)
                    ok = np.isfinite(tt) & (q == 0)
                    if np.sum(ok) < 40: continue
                    tt, flx = tt[ok], flx[ok]
                    H, W = flx.shape[1], flx.shape[2]
                    border = np.zeros((H, W), dtype=bool)
                    border[0, :] = border[-1, :] = border[:, 0] = border[:, -1] = True
                    flx_sub = flx - np.nanmedian(flx[:, border], axis=1)[:, None, None]
                    k0 = int(math.floor((tt[0] - t0) / per))
                    k1 = int(math.ceil((tt[-1] - t0) / per))
                    ev_dips, ev_vars = [], []
                    for k in range(k0, k1 + 1):
                        tc = t0 + k * per
                        dt = tt - tc
                        m_in = np.abs(dt) <= 0.45 * dur_d
                        m_oot = (np.abs(dt) >= 0.75 * dur_d) & (np.abs(dt) <= 2.5 * dur_d)
                        if np.sum(m_in) < 3 or np.sum(m_oot) < 12: continue
                        t_oot, t_in = dt[m_oot], dt[m_in]
                        X = np.vstack([t_oot, np.ones_like(t_oot)]).T
                        Y_oot = np.nan_to_num(flx_sub[m_oot].reshape(len(t_oot), -1), nan=0.0)
                        Y_in = np.nan_to_num(flx_sub[m_in].reshape(len(t_in), -1), nan=0.0)
                        coef, _, _, _ = np.linalg.lstsq(X, Y_oot, rcond=None)
                        mad = 1.4826 * np.median(np.abs(Y_oot - (X @ coef)), axis=0)
                        dip = np.mean(((np.vstack([t_in, np.ones_like(t_in)]).T) @ coef) - Y_in, axis=0)
                        err = np.where(mad <= 1e-6, 1e9, mad / math.sqrt(len(t_in)))
                        ev_dips.append(dip.reshape(H, W))
                        ev_vars.append((err ** 2).reshape(H, W))
                    if not ev_dips: continue
                    w_ev = np.array([1.0 / v for v in ev_vars])
                    dip_sec = np.sum(w_ev * np.array(ev_dips), axis=0) / np.sum(w_ev, axis=0)
                    err_sec = 1.0 / np.sqrt(np.sum(w_ev, axis=0))
                    px_x, px_y = wcs.all_world2pix(ra_g, dec_g, 0)
                    snr_sky = map_coordinates(dip_sec / err_sec, [px_y, px_x], order=1, mode="constant", cval=np.nan)
                    err_sky = map_coordinates(err_sec, [px_y, px_x], order=1, mode="constant", cval=np.nan)
                    ctr_snr, ctr_err = float(snr_sky[16, 16]), float(err_sky[16, 16])
                    if np.isfinite(ctr_snr) and np.isfinite(ctr_err) and ctr_err > 0:
                        sec_maps.append({"sec": sec, "ctr_snr": round(ctr_snr, 2), "ctr_err": ctr_err, "snr_sky": snr_sky})
            except Exception:
                continue
        if not sec_maps: return out
        med_err = float(np.median([m["ctr_err"] for m in sec_maps]))
        r_as = np.hypot(dRA_g, dDec_g)
        kept = [m for m in sec_maps if (float(np.sqrt(np.nanmean(m["snr_sky"][(r_as >= 30.0) & np.isfinite(m["snr_sky"])] ** 2))) <= 3.5 and m["ctr_err"] <= 3.5 * med_err)] or sec_maps
        snr_stack = np.nanmean([m["snr_sky"] for m in kept], axis=0) * math.sqrt(len(kept))
        outer_m = (r_as >= 33.0) & np.isfinite(snr_stack)
        norm_f = max(1.0, float(np.nanstd(snr_stack[outer_m])) if np.any(outer_m) else 1.0)
        snr_cal = snr_stack / norm_f
        inner_m = (r_as <= 36.0) & np.isfinite(snr_cal)
        iy, ix = np.unravel_index(int(np.argmax(np.where(inner_m, snr_cal, -999.0))), snr_cal.shape)
        on_m = (r_as <= 10.5) & np.isfinite(snr_cal)
        out.update({
            "n_sectors": len(sec_maps), "n_kept": len(kept),
            "center_snr_cal": round(float(snr_cal[16, 16]), 2),
            "on_target_10as_snr": round(float(np.nanmax(np.where(on_m, snr_cal, -999.0))), 2),
            "peak_snr_cal": round(float(snr_cal[iy, ix]), 2),
            "peak_dRA_as": round(float(dRA_g[iy, ix]), 1),
            "peak_dDec_as": round(float(dDec_g[iy, ix]), 1),
            "peak_offset_as": round(math.hypot(float(dRA_g[iy, ix]), float(dDec_g[iy, ix])), 1),
        })
    except Exception as e:
        out["err"] = str(e)[:100]
    return out

@app.local_entrypoint()
def main():
    d = (Path(__file__).resolve().parent / "output")
    rep = json.loads((d / "level25_courtroom_report.json").read_text())
    r1 = json.loads((d / "killer_vet_report.json").read_text())["results"]
    r1map = {(int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in r1 if "tic_id" in r}
    want_tics = {339732815, 30400822, 141822624, 260188852, 350861890, 382246532, 271725587, 260505562, 278825764, 382028286, 348992015}
    targs = []
    for r in rep["results"]:
        if r.get("tic_id") in want_tics and (r.get("robust_sky_stack") or {}).get("n_sectors", 0) == 0:
            k = (int(r["tic_id"]), round(float(r["period_days"]), 3))
            b = r1map.get(k, {})
            if b.get("ra_deg"):
                targs.append({
                    "tic_id": r["tic_id"], "period_days": r["period_days"],
                    "epoch_btjd": r["epoch_btjd"], "duration_hours": r["duration_hours"],
                    "ra_deg": b["ra_deg"], "dec_deg": b["dec_deg"],
                })
    print(f"Retrying TESScut gently (6 containers) on {len(targs)} top targets...")
    res = list(retry_one.map(targs))
    (d / "level25_retry15.json").write_text(json.dumps(res, indent=2))
    for x in res:
        print(x)
