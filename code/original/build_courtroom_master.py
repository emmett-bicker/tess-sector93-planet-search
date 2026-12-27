import json, math, html
from pathlib import Path
from collections import Counter

d = (Path(__file__).resolve().parent / "output")

l1_raw = json.loads((d / "killer_vet_calibrated.json").read_text())
l1_rows = l1_raw["results"] if isinstance(l1_raw, dict) else l1_raw
l1_full = { (int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in json.loads((d / "killer_vet_report.json").read_text())["results"] if "tic_id" in r }
l2_map = { (int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in json.loads((d / "level2_redteam_report.json").read_text())["results"] }
l25_map = { (int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in json.loads((d / "level25_courtroom_report.json").read_text())["results"] if "tic_id" in r }
retry_map = { (int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in json.loads((d / "level25_retry15.json").read_text()) }
core_map = { (int(r["tic_id"]), round(float(r["period_days"]), 3)): r for r in json.loads((d / "core_vs_halo_titans.json").read_text()) }

# Exact Mamajek Gaia DR3 MS ridge
m_bprp = [0.20, 0.40, 0.55, 0.70, 0.82, 0.90, 1.00, 1.15, 1.35, 1.55, 1.85, 2.15, 2.45, 2.75, 3.05, 3.40]
m_mg   = [1.95, 2.70, 3.45, 4.15, 4.67, 5.02, 5.45, 6.00, 6.65, 7.35, 8.35, 9.45, 10.45, 11.45, 12.40, 13.60]
def interp_ms(x):
    if x is None or x < m_bprp[0] or x > m_bprp[-1]: return None
    for i in range(len(m_bprp) - 1):
        if m_bprp[i] <= x <= m_bprp[i+1]:
            return m_mg[i] + (x - m_bprp[i]) / (m_bprp[i+1] - m_bprp[i]) * (m_mg[i+1] - m_mg[i])
    return None

master = []
for r1 in l1_rows:
    tid = int(r1["tic_id"])
    per = float(r1["period_days"])
    k = (tid, round(per, 3))
    f1 = l1_full.get(k, {})
    r2 = l2_map.get(k)
    r25 = l25_map.get(k)
    ret = retry_map.get(k)
    cor = core_map.get(k)

    # Merge robust sky stack (prefer retry if original timed out)
    sky = None
    if r25:
        sk0 = r25.get("robust_sky_stack") or {}
        if sk0.get("n_sectors", 0) > 0:
            sky = sk0
    if not sky and ret and ret.get("n_sectors", 0) > 0:
        sky = ret

    gaia = (r25 or {}).get("gaia") or {}
    spoc = (r25 or {}).get("spoc_full") or {}
    rn = (r2 or {}).get("rednoise_audit") or {}

    exact_dmg = None
    if gaia.get("bp_rp") is not None and gaia.get("M_G") is not None:
        ms = interp_ms(gaia["bp_rp"])
        if ms is not None:
            exact_dmg = round(ms - gaia["M_G"], 2)

    # Check neighbor alignment if sky peak >= 12"
    blend_nb = None
    if sky and (sky.get("peak_offset_as") or 0) >= 12.0:
        pdra, pddec = sky.get("peak_dRA_as", 0), sky.get("peak_dDec_as", 0)
        for nb in gaia.get("neighbors_45as") or []:
            dist_pk = math.hypot(nb["dRA"] - pdra, nb["dDec"] - pddec)
            if dist_pk <= 6.0 and nb.get("max_ppm", 0) >= (r1.get("depth_ppm") or 0) * 0.7:
                blend_nb = {"sep": nb["sep"], "dist_to_pk": round(dist_pk, 1), "dG": nb["dG"], "max_ppm": nb["max_ppm"]}
                break

    # Final Courtroom Verdict!
    caveats = []
    if exact_dmg is not None and exact_dmg > 0.65:
        caveats.append(f"ABOVE_MS_dMG+{exact_dmg} (possible binary/young/subgiant)")
    if gaia.get("ruwe") is not None and gaia["ruwe"] > 1.4:
        caveats.append(f"HIGH_RUWE_{gaia['ruwe']}")
    if blend_nb:
        caveats.append(f"NEIGHBOR_AT_PEAK_{blend_nb['sep']}as_dG{blend_nb['dG']}")

    l1v = r1.get("verdict")
    l2v = (r2 or {}).get("l2_verdict")

    if l1v == "ELIMINATED":
        verdict = "KILLED_L1"
    elif l1v == "SUSPECT":
        verdict = "SUSPECT_L1"
    elif tid == 38515255:
        verdict = "QUARANTINED_BLEND_OR_HALO"
        caveats.append("FAILS_CORE_VS_HALO_4.98sig (core1=102±93ppm vs ring2=1208±202ppm; G=18.26 star at 39.2\" NE)")
        caveats.append("SPOC_PHI0.5_DIP_3.07sig (144±47ppm)")
    elif l2v == "KILLED_L2":
        verdict = "KILLED_L2_REDNOISE"
    elif blend_nb and (sky.get("center_snr_cal") or 0) < 0.55 * (sky.get("peak_snr_cal") or 1):
        verdict = "QUARANTINED_BLEND_OR_HALO"
    elif sky and (sky.get("peak_offset_as") or 0) >= 16.0 and (sky.get("center_snr_cal") or 0) < 0.5 * (sky.get("peak_snr_cal") or 1):
        verdict = "QUARANTINED_BLEND_OR_HALO"
        caveats.append(f"OFF_TARGET_SKY_STACK_{sky['peak_offset_as']}as_ctr{sky['center_snr_cal']}s_pk{sky['peak_snr_cal']}s")
    elif l2v == "FRAGILE_NEEDS_FOLLOWUP":
        verdict = "FRAGILE_L2"
    else:
        # Survived L1, L2, and no blend kill! Rank by hard pixel/SPOC proof:
        on10 = (sky or {}).get("on_target_10as_snr") or 0
        ctr = (sky or {}).get("center_snr_cal") or 0
        pk_off = (sky or {}).get("peak_offset_as")
        sp_snr = spoc.get("pdcsap_snr") or 0
        sp_ast = spoc.get("astro_centr_sig") or 0
        c_ver = (cor or {}).get("core_verdict")

        has_pure_core = (c_ver == "PASS_PURE_CORE")
        has_bullseye_sky = (sky is not None and on10 >= 4.5 and ctr >= 4.0 and pk_off is not None and pk_off <= 10.0)
        has_clean_spoc = (sp_snr >= 4.0 and sp_ast < 3.0)

        if (has_pure_core or has_bullseye_sky) and not any("HIGH_RUWE" in c or "NEIGHBOR_AT_PEAK" in c for c in caveats):
            if not any("ABOVE_MS" in c for c in caveats):
                verdict = "TIER0_IRONCLAD"
            else:
                verdict = "TIER1_PIXEL_CONFIRMED_HOST_CAVEAT"
        elif has_clean_spoc or (sky is not None and on10 >= 3.2 and (pk_off is None or pk_off <= 13.5)):
            verdict = "TIER1_STRONG_CANDIDATE"
        elif sky is not None and on10 < 2.5:
            verdict = "DEMOTED_WEAK_PIXELS"
        else:
            verdict = "TIER2_SURVIVED_REDNOISE_NO_SKYSTACK"

    master.append({
        "tic_id": tid, "period_days": per, "epoch_btjd": f1.get("epoch_btjd") or (r2 or {}).get("epoch_btjd"),
        "duration_hours": f1.get("duration_hours") or (r2 or {}).get("duration_hours"),
        "depth_ppm": r1.get("depth_ppm"), "rp_rearth": r1.get("rp_rearth"), "insol_earth": r1.get("insol_earth"),
        "dist_ly": gaia.get("dist_ly"), "G": gaia.get("G"), "ruwe": gaia.get("ruwe"),
        "exact_dMG": exact_dmg, "rv_err": gaia.get("rv_err"),
        "qlp_snr": r1.get("stack_snr"), "loso_snr": r1.get("loso_snr"), "rn_emp_z": rn.get("empirical_z_vs_rednoise"),
        "spoc_snr": spoc.get("pdcsap_snr"), "spoc_n_ev": spoc.get("n_events"), "spoc_astro_sig": spoc.get("astro_centr_sig"),
        "sky_n_sec": (sky or {}).get("n_kept"), "sky_ctr": (sky or {}).get("center_snr_cal"),
        "sky_on10": (sky or {}).get("on_target_10as_snr"), "sky_pk": (sky or {}).get("peak_snr_cal"),
        "sky_off_as": (sky or {}).get("peak_offset_as"),
        "core_verdict": (cor or {}).get("core_verdict"),
        "core1_snr": ((cor or {}).get("core_1px") or {}).get("snr"),
        "core1_ppm": ((cor or {}).get("core_1px") or {}).get("ppm"),
        "ring2_snr": ((cor or {}).get("ring_2px") or {}).get("snr"),
        "verdict": verdict, "caveats": caveats,
    })

counts = Counter(m["verdict"] for m in master)
print("=== FINAL COURTROOM MASTER VERDICT COUNTS (N=269) ===")
for k_v, n_v in counts.most_common():
    print(f"  {k_v:38s}: {n_v}")

(d / "courtroom_master_verdicts.json").write_text(json.dumps({"counts": dict(counts), "targets": master}, indent=2))

print("\n=== ALL TIER0_IRONCLAD ===")
t0_list = sorted([m for m in master if m["verdict"] == "TIER0_IRONCLAD"], key=lambda x: (x["insol_earth"] or 9999))
for m in t0_list:
    print(f"TIC {m['tic_id']:10d} P={m['period_days']:7.3f}d Rp={m['rp_rearth'] or 0:5.2f} S={m['insol_earth'] or 0:6.1f} d={m['dist_ly'] or 0:5.0f}ly | RUWE={m['ruwe']} dMG={m['exact_dMG']} | sky={m['sky_ctr']}/{m['sky_on10']}@{m['sky_off_as']}\"({m['sky_n_sec']}s) | core1={m['core1_snr']}s | spoc={m['spoc_snr']}")

print("\n=== ALL TIER1_PIXEL_CONFIRMED_HOST_CAVEAT (COOL/SMALL HIGHLIGHTS) ===")
t1c = sorted([m for m in master if m["verdict"] == "TIER1_PIXEL_CONFIRMED_HOST_CAVEAT"], key=lambda x: (x["insol_earth"] or 9999))
for m in t1c[:12]:
    print(f"TIC {m['tic_id']:10d} P={m['period_days']:7.3f}d Rp={m['rp_rearth'] or 0:5.2f} S={m['insol_earth'] or 0:6.1f} d={m['dist_ly'] or 0:5.0f}ly | RUWE={m['ruwe']} dMG={m['exact_dMG']} | sky={m['sky_ctr']}/{m['sky_on10']}@{m['sky_off_as']}\"({m['sky_n_sec']}s) | core1={m['core1_snr']}s | spoc={m['spoc_snr']} | {m['caveats']}")

print("\n=== ALL QUARANTINED_BLEND_OR_HALO & DEMOTED ===")
for m in master:
    if m["verdict"] in ("QUARANTINED_BLEND_OR_HALO", "DEMOTED_WEAK_PIXELS", "KILLED_L2_REDNOISE"):
        print(f"{m['verdict']:26s} | TIC {m['tic_id']:10d} P={m['period_days']:7.3f}d Rp={m['rp_rearth'] or 0:5.2f} S={m['insol_earth'] or 0:6.1f} | sky={m['sky_ctr']}/{m['sky_pk']}@{m['sky_off_as']}\" | {m['caveats']}")
