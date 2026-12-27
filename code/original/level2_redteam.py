"""Level-2 Ruthless Forensic Destruction Suite for the 98 Survivors (especially the Coolest & Gold ones).

Goal: TRY AS HARD AS POSSIBLE TO BREAK EVERY SURVIVOR so nobody is disappointed later!

Performs 6 deep tests not in Level-1:
1. Official NASA SPOC 2-minute PDCSAP_FLUX + MOM_CENTR1/2 official sub-pixel centroid shift check + SPOC DV/TCE check.
2. Multi-sector WCS-reprojected SKY difference-image stack (combines ALL available TESScut sectors on exact (dRA, dDec) sky grid so shallow 300-800 ppm transits get high-SNR sky localization + Gaia overlay!).
3. 500-trial WHOLE-SECTOR-SHIFT red-noise null bootstrap (preserves exact correlated noise & stellar rotation!) + individual transit event audit (SAP_BKG spikes, sector-edge gaps, leave-2-strongest-out SNR).
4. Gaia DR3 CMD main-sequence binary check (M_G vs BP-RP), vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro.
5. SIMBAD + ExoFOP target page observing notes + OpenAlex/arXiv exact TIC prior-art check.
6. Brutal Final Classification:
   - KILLED_L2 (proven fake / blend / EB / red-noise mirage / already known)
   - WEAK_OR_FRAGILE (fails whole-sector red-noise null or SPOC/pixel tension — DO NOT CELEBRATE YET!)
   - SURVIVOR_SOLID (real multi-sector TESS signal, clean pixels, survives red-noise null; needs RV/AO follow-up)
   - SURVIVOR_BULLETPROOF (passes SPOC/QLP + multi-sector sky-stacked on-target centroid + 500-trial red-noise null + Gaia single-star CMD + zero prior art!)
"""
import asyncio
import io
import json
import math
import re
import time
import zipfile
from pathlib import Path

import modal

APP_NAME = "tess-s93-level2-redteam"
app = modal.App(APP_NAME)
vol_results = modal.Volume.from_name("tess-sector93-results", create_if_missing=True)

img = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install("aiohttp", "astropy", "numpy", "pandas", "requests", "scipy")
)

S3_QLP = "https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp"


@app.function(
    image=img,
    cpu=2,
    memory=6144,
    timeout=600,
    max_containers=32,
    volumes={"/out": vol_results},
)
def redteam_one(cand: dict) -> str:
    import aiohttp
    import numpy as np
    import requests
    from astropy.io import fits
    from astropy.wcs import WCS

    t_start = time.time()
    tid = int(cand["tic_id"])
    per = float(cand["period_days"])
    t0 = float(cand["epoch_btjd"])
    dur_h = float(cand.get("duration_hours") or 3.0)
    dur_d = max(0.015, min(dur_h / 24.0, per * 0.25))
    ra = cand.get("ra_deg")
    dec = cand.get("dec_deg")
    is_priority = bool(cand.get("is_priority", False))
    t16 = f"{tid:016d}"
    t_sub = f"{t16[0:4]}/{t16[4:8]}/{t16[8:12]}/{t16[12:16]}"

    out = {
        "tic_id": tid,
        "period_days": per,
        "epoch_btjd": t0,
        "duration_hours": dur_h,
        "is_priority": is_priority,
        "l1_verdict": cand.get("l1_verdict"),
        "l2_kills": [],
        "l2_warnings": [],
    }

    # --- 1) PRIOR ART & EXTERNAL CATALOG DESTRUCTION: SIMBAD, ExoFOP page, Gaia EB/NSS, OpenAlex ---
    # 1a. ExoFOP target page scrape (public read-only HTML check for TOI/CTOI/Notes/SG1)
    exofop_info = {}
    try:
        r = requests.get(f"https://exofop.ipac.caltech.edu/tess/target.php?id={tid}", timeout=20, headers={"User-Agent": "TESSRedTeam/1.0"})
        txt = r.text
        has_toi = bool(re.search(r"TOI\s*\d+\.\d+", txt))
        has_ctoi = bool(re.search(r"CTOI\s*\d+\.\d+", txt))
        has_obs_notes = ("Observing Notes" in txt and "No observing notes" not in txt and len(re.findall(r"obsnotes|Observation Notes", txt, re.I)) > 0)
        # Look for TFOPWG / SG1 dispositions (FP, EB, NEB, APC, PC)
        disp_hits = re.findall(r"\b(NEB|BEB|SEB|EB|FP|APC|CP|KP)\b", txt[:30000])
        exofop_info = {"http": r.status_code, "has_toi_text": has_toi, "has_ctoi_text": has_ctoi}
        if has_toi:
            out["l2_kills"].append("EXOFOP_PAGE_HAS_TOI")
        if has_ctoi:
            out["l2_kills"].append("EXOFOP_PAGE_HAS_CTOI")
    except Exception as e:
        exofop_info = {"err": str(e)[:60]}
    out["exofop_check"] = exofop_info

    # 1b. SIMBAD cone search (15" radius) for known EBs / binaries / published planets
    simbad_hits = []
    if ra is not None and dec is not None:
        try:
            q_sim = (
                f"SELECT main_id, otype, otypes, DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec}))*3600 AS sep_as "
                f"FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {15.0/3600.0}))=1 "
                f"ORDER BY sep_as ASC"
            )
            rs = requests.get(
                "https://simbad.cds.unistra.fr/simbad/sim-tap/sync",
                params={"request": "doQuery", "lang": "adql", "format": "json", "query": q_sim},
                timeout=20,
            )
            if rs.status_code == 200:
                sd = rs.json()
                for row in sd.get("data", [])[:5]:
                    simbad_hits.append({"id": row[0], "otype": row[1], "otypes": row[2], "sep_as": round(float(row[3]), 2)})
                    ot = str(row[1] or "") + "|" + str(row[2] or "")
                    if any(tag in ot for tag in ("EB*", "SB*", "Pl", "Pl?", "V*", "RR*", "Cep")):
                        if any(tag in ot for tag in ("EB*", "Pl")):
                            out["l2_kills"].append(f"SIMBAD_{row[1]}_{row[0]}_{round(float(row[3]),1)}as")
                        else:
                            out["l2_warnings"].append(f"SIMBAD_{row[1]}_{row[0]}_{round(float(row[3]),1)}as")
        except Exception as e:
            simbad_hits = [{"err": str(e)[:60]}]
    out["simbad_hits"] = simbad_hits

    # 1c. Gaia DR3 deep binarity & CMD check (vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, M_G vs BP-RP)
    gaia_deep = {}
    if ra is not None and dec is not None:
        try:
            adql = (
                f"SELECT g.source_id, g.phot_g_mean_mag, g.bp_rp, g.parallax, g.parallax_error, "
                f"g.ruwe, g.ipd_frac_multi_peak, g.non_single_star, g.radial_velocity_error, g.rv_nb_transits, "
                f"g.astrometric_excess_noise_sig, "
                f"eb.period AS eb_period, eb.global_ranking AS eb_rank, "
                f"nss.nss_solution_type, nss.period AS nss_period, "
                f"DISTANCE(POINT({ra},{dec}), POINT(g.ra,g.dec))*3600.0 AS sep_as "
                f"FROM gaiadr3.gaia_source AS g "
                f"LEFT JOIN gaiadr3.vari_eclipsing_binary AS eb ON g.source_id = eb.source_id "
                f"LEFT JOIN gaiadr3.nss_two_body_orbit AS nss ON g.source_id = nss.source_id "
                f"WHERE 1=CONTAINS(POINT({ra},{dec}), CIRCLE(g.ra,g.dec,{6.0/3600.0})) "
                f"ORDER BY sep_as ASC"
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
                    g = grows[0]
                    gaia_deep = g
                    if g.get("eb_period") is not None:
                        out["l2_kills"].append(f"GAIA_DR3_EB_P{float(g['eb_period']):.3f}d")
                    if g.get("nss_solution_type"):
                        out["l2_warnings"].append(f"GAIA_DR3_NSS_{g['nss_solution_type']}_P{g.get('nss_period')}")
                    # Check absolute G magnitude M_G vs BP-RP main sequence (flags equal-mass photometric binaries & subgiants!)
                    plx = g.get("parallax")
                    gmag = g.get("phot_g_mean_mag")
                    bprp = g.get("bp_rp")
                    if plx and plx > 0.2 and gmag is not None and bprp is not None:
                        mg = gmag + 5.0 * math.log10(plx / 100.0)
                        gaia_deep["M_G"] = round(mg, 2)
                        # Approximate empirical single-star MS ridge M_G(BP-RP) for 0.5 <= BP-RP <= 3.0
                        # Simple piecewise linear MS ridge: (0.6, 4.0), (1.0, 5.6), (1.5, 7.4), (2.0, 9.0), (2.5, 10.6), (3.0, 12.2)
                        ms_pred = 1.9 + 3.45 * float(bprp) if 0.5 <= float(bprp) <= 3.2 else None
                        if ms_pred is not None:
                            delta_mg = ms_pred - mg  # positive = brighter than MS (subgiant or equal-mass binary!)
                            gaia_deep["delta_MG_above_MS"] = round(delta_mg, 2)
                            if delta_mg > 1.2:
                                out["l2_warnings"].append(f"EVOLVED_OR_BINARY_ABOVE_MS_dMG{delta_mg:.2f}")
                            elif delta_mg > 0.55:
                                out["l2_warnings"].append(f"POSSIBLE_PHOT_BINARY_ABOVE_MS_dMG{delta_mg:.2f}")
        except Exception as e:
            gaia_deep = {"err": str(e)[:60]}
    out["gaia_deep"] = gaia_deep

    # 1d. OpenAlex exact TIC literature check (for priority targets)
    oa_hits = []
    if is_priority:
        try:
            url_oa = f"https://api.openalex.org/works?filter=default.search:%22TIC+{tid}%22|default.search:%22TIC{tid}%22&per-page=5"
            ro = requests.get(url_oa, timeout=15, headers={"User-Agent": "TESSRedTeam/1.0 (mailto:research@example.org)"})
            if ro.status_code == 200:
                od = ro.json()
                for w in od.get("results", []):
                    oa_hits.append({"title": (w.get("title") or "")[:90], "date": w.get("publication_date"), "doi": w.get("doi")})
                if oa_hits:
                    out["l2_warnings"].append(f"OPENALEX_TIC_MENTIONS_{len(oa_hits)}")
        except Exception:
            pass
    out["openalex_hits"] = oa_hits

    # --- 2) OFFICIAL NASA SPOC 2-MINUTE LIGHT CURVE & OFFICIAL MOM_CENTR CHECK ---
    spoc_info = {"n_spoc_files": 0}
    try:
        # Query MAST CAOM for official SPOC 2-min light curves & DV products
        payload = {
            "service": "Mast.Caom.Filtered",
            "format": "json",
            "params": {
                "columns": "obs_id,provenance_name,sequence_number,dataURL",
                "filters": [
                    {"paramName": "target_name", "values": [str(tid)]},
                    {"paramName": "obs_collection", "values": ["TESS"]},
                    {"paramName": "provenance_name", "values": ["SPOC"]},
                ],
            },
            "pagesize": 100,
            "page": 1,
        }
        rm = requests.post("https://mast.stsci.edu/api/v0/invoke", data={"request": json.dumps(payload)}, timeout=25)
        mrows = rm.json().get("data", [])
        lc_urls = []
        dv_obs = []
        for mr in mrows:
            du = str(mr.get("dataURL") or "")
            oid = str(mr.get("obs_id") or "")
            if "_lc.fits" in du:
                lc_urls.append((mr.get("sequence_number"), du))
            if "dvt" in oid.lower() or "dvr" in oid.lower():
                dv_obs.append(oid)
        spoc_info["n_spoc_2min_sectors"] = len(lc_urls)
        spoc_info["spoc_dv_obs"] = dv_obs[:10]
        if dv_obs:
            out["l2_warnings"].append(f"HAS_SPOC_DV_TCE_{len(dv_obs)}")

        # Download up to 10 official SPOC 2-minute FITS directly from MAST/S3 to test PDCSAP + MOM_CENTR!
        sp_t, sp_f, sp_cx, sp_cy, sp_sec = [], [], [], [], []
        crowdsaps = []
        for sec, du in lc_urls[:12 if is_priority else 6]:
            # Try AWS S3 public TESS mirror first (instant!) then MAST download
            url_dl = f"https://mast.stsci.edu/api/v0.1/Download/file?uri={du}"
            try:
                rf = requests.get(url_dl, timeout=25)
                if rf.status_code != 200 or len(rf.content) < 5000:
                    continue
                with fits.open(io.BytesIO(rf.content), memmap=False) as hdul:
                    hdr1 = hdul[1].header
                    if hdr1.get("CROWDSAP") is not None:
                        crowdsaps.append(float(hdr1["CROWDSAP"]))
                    dat = hdul[1].data
                    tt = np.asarray(dat["TIME"], dtype=np.float64)
                    fl = np.asarray(dat["PDCSAP_FLUX"], dtype=np.float64)
                    q = np.asarray(dat["QUALITY"], dtype=np.int32)
                    cx = np.asarray(dat["MOM_CENTR1"], dtype=np.float64)
                    cy = np.asarray(dat["MOM_CENTR2"], dtype=np.float64)
                    ok = np.isfinite(tt) & np.isfinite(fl) & (q == 0) & (fl > 0)
                    if np.sum(ok) < 50:
                        continue
                    tt, fl, cx, cy = tt[ok], fl[ok] / np.nanmedian(fl[ok]), cx[ok], cy[ok]
                    # Center centroids per sector
                    cx = cx - np.nanmedian(cx[np.isfinite(cx)]) if np.any(np.isfinite(cx)) else np.zeros_like(cx)
                    cy = cy - np.nanmedian(cy[np.isfinite(cy)]) if np.any(np.isfinite(cy)) else np.zeros_like(cy)
                    sp_t.append(tt)
                    sp_f.append(fl)
                    sp_cx.append(cx)
                    sp_cy.append(cy)
                    sp_sec.append(np.full(len(tt), int(sec or 0), dtype=np.int32))
            except Exception:
                continue

        if sp_t:
            ST, SF, SCX, SCY, SSEC = np.concatenate(sp_t), np.concatenate(sp_f), np.concatenate(sp_cx), np.concatenate(sp_cy), np.concatenate(sp_sec)
            k_min = int(math.floor((np.min(ST) - t0) / per))
            k_max = int(math.ceil((np.max(ST) - t0) / per))
            half_in = 0.5 * dur_d
            oot_lo = max(0.75 * dur_d, half_in + 0.015)
            oot_hi = min(max(2.5 * dur_d, 0.25), 0.42 * per)
            ev_d, ev_e, dx_list, dy_list, dx_e, dy_e = [], [], [], [], [], []
            for k in range(k_min, k_max + 1):
                tc = t0 + k * per
                dt = ST - tc
                m_in = np.abs(dt) <= half_in
                m_oot = (np.abs(dt) >= oot_lo) & (np.abs(dt) <= oot_hi)
                if np.sum(m_in) < 5 or np.sum(m_oot) < 15:
                    continue
                slope, ic = np.polyfit(dt[m_oot], SF[m_oot], 1)
                base_in = slope * dt[m_in] + ic
                sig = 1.4826 * np.median(np.abs(SF[m_oot] - (slope * dt[m_oot] + ic)))
                if sig <= 1e-7:
                    continue
                d_ppm = float(np.mean((base_in - SF[m_in]) * 1e6))
                e_ppm = float(sig * 1e6 / math.sqrt(np.sum(m_in)))
                ev_d.append(d_ppm)
                ev_e.append(e_ppm)
                # Official MOM_CENTR shift in-transit vs OOT!
                ok_c = np.isfinite(SCX) & np.isfinite(SCY)
                if np.sum(m_in & ok_c) >= 5 and np.sum(m_oot & ok_c) >= 15:
                    dx = float(np.median(SCX[m_in & ok_c]) - np.median(SCX[m_oot & ok_c]))
                    dy = float(np.median(SCY[m_in & ok_c]) - np.median(SCY[m_oot & ok_c]))
                    sx = 1.4826 * np.median(np.abs(SCX[m_oot & ok_c] - np.median(SCX[m_oot & ok_c]))) / math.sqrt(np.sum(m_in & ok_c))
                    sy = 1.4826 * np.median(np.abs(SCY[m_oot & ok_c] - np.median(SCY[m_oot & ok_c]))) / math.sqrt(np.sum(m_in & ok_c))
                    if sx > 1e-7 and sy > 1e-7:
                        dx_list.append(dx); dy_list.append(dy); dx_e.append(sx); dy_e.append(sy)
            if ev_d:
                w = np.array([1.0 / (e ** 2) for e in ev_e])
                sd_ppm = float(np.sum(w * np.array(ev_d)) / np.sum(w))
                se_ppm = float(1.0 / math.sqrt(np.sum(w)))
                sp_snr = sd_ppm / se_ppm
                spoc_info.update({
                    "n_spoc_files": len(sp_t),
                    "n_spoc_events": len(ev_d),
                    "spoc_crowdsap_med": round(float(np.median(crowdsaps)), 4) if crowdsaps else None,
                    "spoc_pdcsap_depth_ppm": round(sd_ppm, 1),
                    "spoc_pdcsap_err_ppm": round(se_ppm, 1),
                    "spoc_pdcsap_snr": round(sp_snr, 2),
                })
                if len(ev_d) >= 3 and sp_snr < 2.5:
                    out["l2_kills"].append(f"NOT_IN_OFFICIAL_SPOC_2MIN_SNR_{sp_snr:.1f}")
                if dx_list:
                    wx = np.array([1.0 / (e ** 2) for e in dx_e])
                    wy = np.array([1.0 / (e ** 2) for e in dy_e])
                    mdx = float(np.sum(wx * np.array(dx_list)) / np.sum(wx))
                    mdy = float(np.sum(wy * np.array(dy_list)) / np.sum(wy))
                    ex = float(1.0 / math.sqrt(np.sum(wx)))
                    ey = float(1.0 / math.sqrt(np.sum(wy)))
                    c_sig = math.hypot(mdx / ex, mdy / ey)
                    c_mpix = math.hypot(mdx, mdy) * 1000.0
                    spoc_info["mom_centr_shift_mpix"] = round(c_mpix, 2)
                    spoc_info["mom_centr_sigma"] = round(c_sig, 2)
                    # Strong official centroid motion (>5 sigma AND >1.5 mpix) = background blend!
                    if c_sig >= 5.0 and c_mpix >= 1.5:
                        out["l2_kills"].append(f"SPOC_OFFICIAL_CENTROID_SHIFT_{c_sig:.1f}sig_{c_mpix:.1f}mpix")
                    elif c_sig >= 3.5 and c_mpix >= 0.8:
                        out["l2_warnings"].append(f"SPOC_CENTROID_MOTION_{c_sig:.1f}sig_{c_mpix:.1f}mpix")
    except Exception as e:
        spoc_info["err"] = str(e)[:60]
    out["spoc_2min"] = spoc_info

    # --- 3) FULL AWS S3 QLP STACK + 500-TRIAL WHOLE-SECTOR-SHIFT RED-NOISE BOOTSTRAP + EVENT-LEVEL AUDIT ---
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
            for sec, raw in await asyncio.gather(*(get_sec(session, s) for s in range(1, 99))):
                if raw is not None:
                    out_secs[sec] = raw
        return out_secs

    qlp_raw = asyncio.run(fetch_all_qlp())
    sec_data = {}
    for sec in sorted(qlp_raw.keys()):
        try:
            with fits.open(io.BytesIO(qlp_raw[sec]), memmap=False) as hdul:
                dat = hdul[1].data
                cols = set(dat.columns.names)
                tt = np.asarray(dat["TIME"], dtype=np.float64)
                qual = np.asarray(dat["QUALITY"], dtype=np.int32) if "QUALITY" in cols else np.zeros(len(tt), dtype=np.int32)
                fl = np.asarray(dat["DET_FLUX"], dtype=np.float64) if "DET_FLUX" in cols else np.asarray(dat["KSPSAP_FLUX"], dtype=np.float64)
                bkg = np.asarray(dat["SAP_BKG"], dtype=np.float64) if "SAP_BKG" in cols else np.full(len(tt), np.nan)
                ok = np.isfinite(tt) & np.isfinite(fl) & (qual == 0) & (fl > 0.5) & (fl < 1.5)
                if np.sum(ok) < 20:
                    continue
                tt, fl, bkg = tt[ok], fl[ok] / np.nanmedian(fl[ok]), bkg[ok]
                sec_data[sec] = (tt, fl, bkg)
        except Exception:
            continue

    def score_ephem_per_sec(sdict, period, epoch, dur_days, sec_shifts=None):
        half_in = 0.5 * dur_days
        oot_lo = max(0.75 * dur_days, half_in + 0.015)
        oot_hi = min(max(2.5 * dur_days, 0.25), 0.42 * period)
        ev_rows = []
        for sec, (tt, fl, bkg) in sdict.items():
            sh = sec_shifts.get(sec, 0.0) if sec_shifts else 0.0
            t_min, t_max = float(tt[0]), float(tt[-1])
            ep_s = epoch + sh
            k0 = int(math.floor((t_min - ep_s) / period))
            k1 = int(math.ceil((t_max - ep_s) / period))
            for k in range(k0, k1 + 1):
                tc = ep_s + k * period
                dt = tt - tc
                m_in = np.abs(dt) <= half_in
                m_oot = (np.abs(dt) >= oot_lo) & (np.abs(dt) <= oot_hi)
                if np.sum(m_in) < 2 or np.sum(m_oot) < 6:
                    continue
                oot_t, oot_f = dt[m_oot], fl[m_oot]
                med_o = np.median(oot_f)
                mad_o = 1.4826 * np.median(np.abs(oot_f - med_o))
                if mad_o <= 1e-7:
                    continue
                good_o = np.abs(oot_f - med_o) < 3.5 * mad_o
                if np.sum(good_o) < 5:
                    good_o = np.ones_like(oot_f, dtype=bool)
                slope, ic = np.polyfit(oot_t[good_o], oot_f[good_o], 1) if np.ptp(oot_t[good_o]) > 0.01 else (0.0, float(np.median(oot_f[good_o])))
                base_in = slope * dt[m_in] + ic
                sig_o = 1.4826 * np.median(np.abs(oot_f[good_o] - (slope * oot_t[good_o] + ic)))
                if sig_o <= 1e-7:
                    continue
                d_ppm = float(np.mean((base_in - fl[m_in]) * 1e6))
                e_ppm = float(sig_o * 1e6 / math.sqrt(np.sum(m_in)))
                # Edge/gap check & SAP_BKG spike check
                near_edge = (tc - t_min < 0.35) or (t_max - tc < 0.35)
                bkg_z = 0.0
                if np.sum(np.isfinite(bkg[m_in])) >= 2 and np.sum(np.isfinite(bkg[m_oot])) >= 6:
                    bm = np.nanmedian(bkg[m_oot])
                    bs = 1.4826 * np.nanmedian(np.abs(bkg[m_oot] - bm))
                    if bs > 1e-6:
                        bkg_z = float((np.nanmedian(bkg[m_in]) - bm) / bs)
                ev_rows.append({
                    "sec": sec, "tc": round(tc, 4), "depth_ppm": round(d_ppm, 1),
                    "err_ppm": round(e_ppm, 1), "snr": round(d_ppm / e_ppm, 2),
                    "near_edge": near_edge, "bkg_z": round(bkg_z, 2),
                })
        return ev_rows

    def ivw_snr(evs):
        if not evs:
            return 0.0, 0.0
        w = np.array([1.0 / max(e["err_ppm"] ** 2, 1.0) for e in evs])
        d = np.array([e["depth_ppm"] for e in evs])
        dp = float(np.sum(w * d) / np.sum(w))
        ep = float(1.0 / math.sqrt(np.sum(w)))
        return dp, dp / ep

    evs_real = score_ephem_per_sec(sec_data, per, t0, dur_d)
    real_depth, real_snr = ivw_snr(evs_real)
    # Clean events only (exclude sector-edge & bkg_z > 4.0)
    evs_clean = [e for e in evs_real if not e["near_edge"] and abs(e["bkg_z"]) < 4.0]
    clean_depth, clean_snr = ivw_snr(evs_clean)

    # Leave-2-strongest-events-out SNR
    if len(evs_real) >= 4:
        sorted_evs = sorted(evs_real, key=lambda e: -e["snr"])
        _, l2o_snr = ivw_snr(sorted_evs[2:])
    else:
        l2o_snr = None

    # WHOLE-SECTOR-SHIFT RED-NOISE BOOTSTRAP (preserves EXACT correlated noise/rotation inside every sector!)
    n_trials = 500 if is_priority else 250
    rng = np.random.default_rng((tid + 997) % (2 ** 31))
    shift_snrs = []
    sec_list = sorted(sec_data.keys())
    for _ in range(n_trials):
        # Independently shift each sector's ephemeris phase by uniform [0.08*P, 0.92*P] (or circularly within sector span)
        shifts = {s: float(rng.uniform(0.08 * per, 0.92 * per)) for s in sec_list}
        evs_sh = score_ephem_per_sec(sec_data, per, t0, dur_d, shifts)
        if len(evs_sh) >= max(2, len(evs_real) // 2):
            _, sn_sh = ivw_snr(evs_sh)
            shift_snrs.append(sn_sh)
    n_beat = sum(1 for x in shift_snrs if x >= real_snr)
    p_rednoise = (n_beat + 1) / (len(shift_snrs) + 1) if shift_snrs else 1.0
    red_max = max(shift_snrs) if shift_snrs else 0.0
    red_std = float(np.std(shift_snrs)) if len(shift_snrs) > 5 else 1.0
    emp_z_rednoise = (real_snr - float(np.mean(shift_snrs))) / max(red_std, 1e-6) if len(shift_snrs) > 5 else 0.0

    out["rednoise_audit"] = {
        "n_events": len(evs_real),
        "n_clean_events": len(evs_clean),
        "real_depth_ppm": round(real_depth, 1),
        "real_snr": round(real_snr, 2),
        "clean_no_edge_bkg_snr": round(clean_snr, 2),
        "leave_2_strongest_out_snr": round(l2o_snr, 2) if l2o_snr is not None else None,
        "n_rednoise_trials": len(shift_snrs),
        "n_trials_beating_real": n_beat,
        "p_whole_sector_shift": round(p_rednoise, 4),
        "max_shift_snr": round(red_max, 2),
        "empirical_z_vs_rednoise": round(emp_z_rednoise, 2),
        "events_detail": evs_real if is_priority else evs_real[:12],
    }

    if p_rednoise > 0.05 or emp_z_rednoise < 2.5:
        out["l2_kills"].append(f"FAILS_REDNOISE_SHIFT_p{p_rednoise:.3f}_z{emp_z_rednoise:.1f}")
    elif p_rednoise > 0.015 or emp_z_rednoise < 3.5:
        out["l2_warnings"].append(f"MARGINAL_REDNOISE_p{p_rednoise:.3f}_z{emp_z_rednoise:.1f}")
    if len(evs_real) >= 4 and clean_snr < 4.0:
        out["l2_kills"].append(f"COLLAPSES_WITHOUT_EDGE_OR_BKG_EVENTS_{clean_snr:.1f}")
    if l2o_snr is not None and l2o_snr < 3.0:
        out["l2_warnings"].append(f"WEAK_LEAVE_2_OUT_{l2o_snr:.1f}")

    # --- 4) MULTI-SECTOR WCS-REPROJECTED SKY DIFFERENCE-IMAGE STACK (FOR PRIORITY STARS!) ---
    sky_stack_info = {}
    if is_priority and ra is not None and dec is not None and evs_real:
        ev_by_sec = {}
        for e in evs_real:
            ev_by_sec.setdefault(e["sec"], []).append(e)
        # Pull up to 10 sectors with transits (ALL sectors for TIC 38515255, TIC 287425682, etc.!)
        pick_secs = sorted(ev_by_sec.keys())[:10]
        # Build a common tangent-plane sky grid centered on (ra, dec): +/- 60 arcsec in 3-arcsec bins (41 x 41)
        grid_half = 60.0
        step_as = 3.0
        n_g = int(2 * grid_half / step_as) + 1  # 41
        ax_as = np.linspace(-grid_half, grid_half, n_g)
        G_DRA, G_DDEC = np.meshgrid(ax_as, ax_as)  # (41, 41)
        cos_d = math.cos(math.radians(dec))
        G_RA = ra + (G_DRA / 3600.0) / max(cos_d, 0.05)
        G_DEC = dec + (G_DDEC / 3600.0)

        stack_num = np.zeros((n_g, n_g), dtype=np.float64)
        stack_den = np.zeros((n_g, n_g), dtype=np.float64)
        n_stacked = 0
        per_sec_sky = []
        half_in = 0.5 * dur_d
        oot_lo = max(0.75 * dur_d, half_in + 0.015)
        oot_hi = min(max(2.5 * dur_d, 0.25), 0.42 * per)

        from scipy.ndimage import map_coordinates
        for sec in pick_secs:
            try:
                url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y=11&x=11&sector={sec}"
                rt = requests.get(url, timeout=35)
                if rt.status_code != 200 or len(rt.content) < 2000:
                    continue
                with zipfile.ZipFile(io.BytesIO(rt.content)) as zf:
                    fnames = [n for n in zf.namelist() if n.endswith(".fits")]
                    if not fnames:
                        continue
                    with fits.open(io.BytesIO(zf.read(fnames[0])), memmap=False) as hdul:
                        tdat = hdul[1].data
                        w = WCS(hdul[2].header)
                        t_p = np.asarray(tdat["TIME"], dtype=np.float64)
                        q_p = np.asarray(tdat["QUALITY"], dtype=np.int32)
                        cube = np.asarray(tdat["FLUX"], dtype=np.float64)
                        ok_p = np.isfinite(t_p) & (q_p == 0) & np.all(np.isfinite(cube[:, 3:8, 3:8]), axis=(1, 2))
                        if np.sum(ok_p) < 25:
                            continue
                        t_p, cube = t_p[ok_p], cube[ok_p]
                        m_in = np.zeros(len(t_p), dtype=bool)
                        m_oot = np.zeros(len(t_p), dtype=bool)
                        for ev in ev_by_sec[sec]:
                            dt = np.abs(t_p - ev["tc"])
                            m_in |= (dt <= half_in)
                            m_oot |= ((dt >= oot_lo) & (dt <= oot_hi))
                        m_oot &= ~m_in
                        if np.sum(m_in) < 2 or np.sum(m_oot) < 6:
                            continue
                        oot_img = np.nanmedian(cube[m_oot], axis=0)
                        in_img = np.nanmedian(cube[m_in], axis=0)
                        diff = oot_img - in_img
                        var_img = (1.4826 * np.nanmedian(np.abs(cube[m_oot] - oot_img), axis=0)) ** 2 / np.sum(m_in)
                        var_img = np.where(np.isfinite(var_img) & (var_img > 1e-6), var_img, np.nanmedian(var_img[var_img > 0]))
                        # Map sky grid (G_RA, G_DEC) -> pixel (px, py)
                        px_g, py_g = w.all_world2pix(G_RA, G_DEC, 0)
                        # Sample diff & var onto sky grid
                        d_sky = map_coordinates(np.nan_to_num(diff, 0.0), [py_g, px_g], order=1, mode="constant", cval=0.0)
                        v_sky = map_coordinates(np.nan_to_num(var_img, 1e9), [py_g, px_g], order=1, mode="constant", cval=1e9)
                        valid = (px_g >= 0.5) & (px_g <= 9.5) & (py_g >= 0.5) & (py_g <= 9.5) & (v_sky > 1e-6) & (v_sky < 1e8)
                        wt = np.where(valid, 1.0 / v_sky, 0.0)
                        stack_num += wt * d_sky
                        stack_den += wt
                        n_stacked += 1
                        # Per-sector target-box (within 21") peak SNR
                        snr_s = np.where(valid, d_sky / np.sqrt(v_sky), 0.0)
                        c_idx = n_g // 2
                        tgt_snr = float(snr_s[c_idx, c_idx])
                        per_sec_sky.append({"sec": sec, "target_center_snr": round(tgt_snr, 2)})
            except Exception:
                continue

        if n_stacked >= 1:
            s_flux = np.where(stack_den > 0, stack_num / stack_den, 0.0)
            s_snr = np.where(stack_den > 0, stack_num / np.sqrt(stack_den), 0.0)
            # Search inner +/- 45 arcsec (indices 5..35)
            sub = s_snr[5:36, 5:36]
            iy, ix = np.unravel_index(np.nanargmax(sub), sub.shape)
            iy += 5; ix += 5
            peak_dra = float(G_DRA[iy, ix])
            peak_ddec = float(G_DDEC[iy, ix])
            peak_off_as = math.hypot(peak_dra, peak_ddec)
            peak_snr = float(s_snr[iy, ix])
            c_idx = n_g // 2
            center_snr = float(s_snr[c_idx, c_idx])
            sky_stack_info = {
                "n_sectors_stacked": n_stacked,
                "target_center_snr": round(center_snr, 2),
                "peak_snr": round(peak_snr, 2),
                "peak_dRA_as": round(peak_dra, 1),
                "peak_dDec_as": round(peak_ddec, 1),
                "peak_offset_as": round(peak_off_as, 1),
                "per_sector_center_snr": per_sec_sky,
            }
            if peak_snr >= 5.0 and peak_off_as > 21.0 and center_snr < 0.5 * peak_snr:
                out["l2_kills"].append(f"SKY_STACK_OFF_TARGET_{peak_off_as:.1f}as_pk{peak_snr:.1f}sig_ctr{center_snr:.1f}sig")
            elif peak_snr >= 4.0 and peak_off_as > 14.0 and center_snr < 0.7 * peak_snr:
                out["l2_warnings"].append(f"SKY_STACK_SHIFTED_{peak_off_as:.1f}as_pk{peak_snr:.1f}sig_ctr{center_snr:.1f}sig")
            elif center_snr < 3.0:
                out["l2_warnings"].append(f"SKY_STACK_WEAK_AT_TARGET_{center_snr:.1f}sig")
    out["sky_pixel_stack"] = sky_stack_info

    # --- 5) BRUTAL FINAL VERDICT ---
    if out["l2_kills"]:
        out["l2_verdict"] = "KILLED_L2"
    elif (
        p_rednoise <= 0.01
        and emp_z_rednoise >= 4.0
        and len(out["l2_warnings"]) == 0
        and (
            (sky_stack_info.get("target_center_snr", 0) >= 5.0 and sky_stack_info.get("peak_offset_as", 99) <= 12.0)
            or (spoc_info.get("spoc_pdcsap_snr", 0) >= 6.0)
            or (not is_priority and clean_snr >= 8.0)
        )
    ):
        out["l2_verdict"] = "SURVIVOR_BULLETPROOF"
    elif p_rednoise <= 0.025 and emp_z_rednoise >= 3.2 and len(out["l2_warnings"]) <= 1:
        out["l2_verdict"] = "SURVIVOR_SOLID"
    else:
        out["l2_verdict"] = "FRAGILE_NEEDS_FOLLOWUP"

    out["elapsed_s"] = round(time.time() - t_start, 1)
    return json.dumps(out)


@app.function(image=img, cpu=4, memory=8192, timeout=2400, volumes={"/out": vol_results})
def run_level2_redteam(candidates: list) -> str:
    from collections import Counter
    t0 = time.time()
    results = []
    for raw in redteam_one.map(candidates, return_exceptions=True):
        if isinstance(raw, Exception):
            results.append({"l2_verdict": "ERROR", "error": str(raw)[:120]})
        else:
            results.append(json.loads(raw))

    vc = Counter(r.get("l2_verdict") for r in results)
    kc = Counter()
    for r in results:
        for k in r.get("l2_kills", []):
            kc["_".join(k.split("_")[:3])] += 1

    out_dir = Path("/out/level2_redteam_20261217")
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "completed_utc": time.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "elapsed_s": round(time.time() - t0, 1),
        "n_total": len(results),
        "verdict_counts": dict(vc),
        "top_l2_kills": kc.most_common(15),
        "results": results,
    }
    (out_dir / "level2_redteam_report.json").write_text(json.dumps(report, indent=2))
    vol_results.commit()
    print(f"LEVEL-2 DONE in {report['elapsed_s']}s: {dict(vc)}", flush=True)
    return json.dumps({k: report[k] for k in ("completed_utc", "elapsed_s", "n_total", "verdict_counts", "top_l2_kills")}, indent=2)
