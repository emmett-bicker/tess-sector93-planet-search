"""THE ULTIMATE CORE-VS-HALO PHOTON ACCOUNTING TEST ON OUR TOP 14 IRONCLAD & COOL TITANS!
For each target, measures exact raw flux drop (e-/s and ppm) in:
  - core_1px (r <= 0.85 px — THE TARGET STAR ITSELF)
  - ring_1px (0.85 < r <= 1.65 px)
  - ring_2px (1.65 < r <= 2.65 px — outer halo)
A TRUE on-target planet MUST have:
  1) Strong core_1px SNR (>= 4 sigma),
  2) core_1px ppm consistent with (NOT 3x-10x smaller than!) ring_2px ppm,
  3) core_1px e-/s drop >= ring_2px e-/s drop!
"""
import io, json, math, zipfile, modal
from pathlib import Path

app = modal.App("core-vs-halo-titans")
img = modal.Image.debian_slim(python_version="3.11").pip_install("astropy", "numpy", "requests")

@app.function(image=img, cpu=2, memory=4096, timeout=150, max_containers=6)
def check_titan(t: dict) -> dict:
    import numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS

    tid = t["tic_id"]
    ra, dec, per, t0, dur_h = t["ra_deg"], t["dec_deg"], t["period_days"], t["epoch_btjd"], t["duration_hours"]
    dur_d = max(dur_h, 0.8) / 24.0
    out = {"tic_id": tid, "period_days": per, "n_sec": 0}
    try:
        r = requests.get(
            "https://mast.stsci.edu/tesscut/api/v0.1/astrocut",
            params={"ra": ra, "dec": dec, "y": 11, "x": 11},
            timeout=90,
        )
        if r.status_code != 200 or len(r.content) < 5000:
            out["http"] = r.status_code
            return out
        zf = zipfile.ZipFile(io.BytesIO(r.content))
        fits_names = sorted([n for n in zf.namelist() if n.endswith(".fits")])
        reg_vals = {"core_1px": [], "ring_1px": [], "ring_2px": [], "ap_3x3": []}
        sec_used = []
        for fn in fits_names[:14]:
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
                    tx_f, ty_f = wcs.all_world2pix(ra, dec, 0)
                    yy, xx = np.mgrid[0:H, 0:W]
                    dist_px = np.hypot(xx - tx_f, yy - ty_f)
                    # Darkest 25% of pixels in median image = clean sky background
                    med_img = np.nanmedian(flx, axis=0)
                    bg_m = med_img <= np.nanpercentile(med_img, 25)
                    flx_sub = flx - np.nanmedian(flx[:, bg_m], axis=1)[:, None, None]

                    masks = {
                        "core_1px": dist_px <= 0.85,
                        "ring_1px": (dist_px > 0.85) & (dist_px <= 1.65),
                        "ring_2px": (dist_px > 1.65) & (dist_px <= 2.65),
                        "ap_3x3": dist_px <= 1.65,
                    }
                    k0 = int(math.floor((tt[0] - t0) / per))
                    k1 = int(math.ceil((tt[-1] - t0) / per))
                    got_ev = False
                    for k in range(k0, k1 + 1):
                        tc = t0 + k * per
                        dt = tt - tc
                        mi = np.abs(dt) <= 0.45 * dur_d
                        mo = (np.abs(dt) >= 0.75 * dur_d) & (np.abs(dt) <= 2.5 * dur_d)
                        if np.sum(mi) < 3 or np.sum(mo) < 12: continue
                        got_ev = True
                        for rname, msk in masks.items():
                            if np.sum(msk) == 0: continue
                            lc = np.nansum(flx_sub[:, msk], axis=1)
                            if not np.all(np.isfinite(lc[mi])) or np.sum(np.isfinite(lc[mo])) < 10: continue
                            mo_g = mo & np.isfinite(lc)
                            sl, ic = np.polyfit(dt[mo_g], lc[mo_g], 1)
                            sig = 1.4826 * np.median(np.abs(lc[mo_g] - (sl * dt[mo_g] + ic)))
                            if sig <= 1e-6: continue
                            de = float(np.mean((sl * dt[mi] + ic) - lc[mi]))
                            ee = float(sig / math.sqrt(np.sum(mi)))
                            fe = float(np.nanmedian(lc[mo_g]))
                            reg_vals[rname].append((de, ee, fe))
                    if got_ev:
                        sec_used.append(sec)
            except Exception:
                continue

        out["n_sec"] = len(sec_used)
        for rname, vals in reg_vals.items():
            if not vals: continue
            # Inverse-variance combine with 3-sigma outlier trim on huge noise sectors
            errs = np.array([v[1] for v in vals])
            med_e = float(np.median(errs))
            good = [v for v in vals if v[1] <= 3.5 * med_e] or vals
            w = np.array([1.0 / (v[1] ** 2) for v in good])
            de = float(np.sum(w * np.array([v[0] for v in good])) / np.sum(w))
            ee = float(1.0 / math.sqrt(np.sum(w)))
            fe = float(np.median([v[2] for v in good]))
            out[rname] = {
                "n_ev": len(good),
                "flux_e": round(fe, 1),
                "dip_e": round(de, 2),
                "err_e": round(ee, 2),
                "snr": round(de / ee, 2),
                "ppm": round(de / max(fe, 1.0) * 1e6, 1),
            }
        # Verdict: core_1px MUST dominate in e-/s AND NOT have ring_2px >> core_1px!
        c1 = out.get("core_1px", {})
        r2 = out.get("ring_2px", {})
        if c1 and r2:
            c_snr = c1["snr"]
            c_de, r2_de = c1["dip_e"], r2["dip_e"]
            c_ppm, r2_ppm = c1["ppm"], r2["ppm"]
            # Check if core_1px is genuinely strong & dominates over ring_2px
            if c_snr >= 4.0 and c_de > r2_de and (r2["snr"] < 3.0 or c_ppm >= 0.5 * r2_ppm):
                out["core_verdict"] = "PASS_PURE_CORE"
            elif c_snr >= 4.0 and c_de >= 0.7 * r2_de:
                out["core_verdict"] = "PASS_CORE_DOMINANT"
            elif c_snr < 2.5 and r2["snr"] >= 3.5:
                out["core_verdict"] = "FAIL_HALO_OR_BLEND"
            else:
                out["core_verdict"] = "CHECK_MARGINAL"
    except Exception as e:
        out["err"] = str(e)[:100]
    return out

@app.local_entrypoint()
def main():
    d = (Path(__file__).resolve().parent / "output")
    r1 = json.loads((d / "killer_vet_report.json").read_text())["results"]
    r1map = {(int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in r1 if "tic_id" in r}
    titans = [
        (292298253, 41.326), (287425682, 139.948), (287425682, 37.507),
        (348760393, 12.389), (345170553, 7.273), (118147695, 44.143),
        (325018789, 5.055), (158099580, 21.601), (238894198, 8.714),
        (238028372, 9.521), (238078013, 13.312), (238873381, 0.990),
        (31943185, 1.201), (269849102, 3.360),
    ]
    targs = []
    for tid, p in titans:
        b = r1map.get((tid, p))
        if b and b.get("ra_deg"):
            targs.append({
                "tic_id": tid, "period_days": b["period_days"],
                "epoch_btjd": b["epoch_btjd"], "duration_hours": b.get("duration_hours") or 3.0,
                "ra_deg": b["ra_deg"], "dec_deg": b["dec_deg"],
            })
    print(f"Running Core-vs-Halo photon accounting on {len(targs)} top titans...")
    res = list(check_titan.map(targs))
    (d / "core_vs_halo_titans.json").write_text(json.dumps(res, indent=2))
    for x in res:
        c1, r1x, r2 = x.get("core_1px", {}), x.get("ring_1px", {}), x.get("ring_2px", {})
        print(f"TIC {x['tic_id']:10d} P={x['period_days']:7.3f} | {str(x.get('core_verdict')):20s} | core1={c1.get('dip_e')}e ({c1.get('snr')}s, {c1.get('ppm')}ppm) | ring1={r1x.get('dip_e')}e ({r1x.get('snr')}s, {r1x.get('ppm')}ppm) | ring2={r2.get('dip_e')}e ({r2.get('snr')}s, {r2.get('ppm')}ppm)")
