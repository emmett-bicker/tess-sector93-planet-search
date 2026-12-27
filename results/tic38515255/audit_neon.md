# Independent Audit & Final Verdict: Habitable-Zone Terrestrial Exoplanet Candidate Around TIC 38515255

## Executive Summary & Final Verdict

**FINAL VERDICT: LIKELY REAL EXOPLANET (HIGH-CONFIDENCE HABITABLE-ZONE TERRESTRIAL PLANET CANDIDATE; NOT A KNOWN FALSE POSITIVE — AWAITING DEFINITIVE CONFIRMATION VIA SECTOR 99 / HIGH-RESOLUTION IMAGING)**

After an exhaustive, multi-pipeline, pixel-level, statistical, and archival forensic audit of **TIC 38515255** (Gaia DR3 `4676732787026127104`, TYC `8868-00768-1`, 2MASS `J04102752-6210451`) using **39 sectors of TESS photometry (2018–2025, Sectors 1–98)**, **TESS Target Pixel Files (TPFs)**, **two independent photometric pipelines (SPOC/TESS-SPOC and MIT QLP)**, **5 same-CCD bright control stars**, **Gaia DR2/DR3 astrometry, photometry, and radial velocities**, **2MASS/AllWISE/TIC v8.2**, **ExoFOP-TESS**, **NASA Exoplanet Archive**, **DSS1**, and **arXiv**, we find **strong, convergent evidence that the candidate transit signal is a genuine astrophysical planetary transit on TIC 38515255**, rather than an instrumental artifact, background eclipsing binary, or stellar eclipsing binary:

1. **Consistent Multi-Year Detection Across 8/8 Cleanly Covered Epochs (2018–2025, 2 Cameras, All 4 CCDs):** Under an exact **Matérn-3/2 Gaussian Process (GP) marginalized likelihood** (with correlated stellar noise hyperparameters $A_{\rm GP}=365.1\ \mathrm{ppm}$, $\ell_{\rm GP}=1.088\ \mathrm{d}$ learned strictly from 20 independent out-of-transit 6-day segments of TIC 38515255), all **8 observed transits** are individually positive ($+205$ to $+621\ \mathrm{ppm}$, 7 of 8 individually $>2.1\sigma$), yielding a combined GP-marginalized transit depth of **$409.6 \pm 47.1\ \mathrm{ppm}$ ($\mathrm{GP\ SNR} = +8.70\sigma$, $2\Delta\ln\mathcal{L}=75.6$)** at a slightly refined ephemeris ($P = 142.7858 \pm 0.0005\ \mathrm{d}$, $T_0 = 3768.7680 \pm 0.0033\ \mathrm{BTJD}$, $T_{14} = 6.94\ \mathrm{hr}$; prompt ephemeris gives limb-darkened $\mathrm{GP\ SNR}=+8.09\sigma$, $2\Delta\ln\mathcal{L}=65.5$). Crucially, epoch-to-epoch depths are completely consistent with a constant depth ($\chi^2_{\rm red} = 0.81$ for $\mathrm{dof}=7$), and leave-highest-transit-out GP SNR remains **$+7.25\sigma$** (no single-outlier dominance).
2. **Independent Out-of-Sample Temporal Confirmation:** Training the ephemeris strictly on **Cycles 1–5 (2018–2023, Sectors 1–69, 6 epochs)** yields $P=142.7886\ \mathrm{d}$, $T_0=3768.7996\ \mathrm{BTJD}$ ($\mathrm{GP\ SNR}=+7.29\sigma$) and makes a **zero-free-parameter blind prediction** for **Cycle 7 (2025, Sectors 90 & 96)**. Both 2025 epochs are independently recovered on schedule ($+424 \pm 138\ \mathrm{ppm}$ in S90 and $+353 \pm 120\ \mathrm{ppm}$ in S96; **combined blind out-of-sample $\mathrm{GP\ SNR} = +4.23\sigma$, $p = 1.16 \times 10^{-5}$**).
3. **Independent Pipeline & Multi-Aperture Verification:** The completely independent **MIT QLP** FFI pipeline independently recovers all 7 QLP-covered epochs (`S01, S27, S32, S38, S69, S90, S96`) with a combined depth of **$+454.3 \pm 35.7\ \mathrm{ppm}$ ($\mathrm{SNR}=+12.72$)** and constant depth across QLP Small, Optimal, and Large apertures (`SML = +425 ppm`, `OPT = +432 ppm`, `LAG = +448 ppm` across S01–S90).
4. **Instrumental/Spacecraft Systematics Ruled Out:** Five bright control stars ($T = 9.3\text{--}10.1$) within $0.4^\circ$ on the exact same TESS Camera/CCD show a combined mean depth of **$-9.1\ \mathrm{ppm}$** at the exact same transit epochs. No reaction-wheel momentum dumps occur within $\pm 9\ \mathrm{hr}$ of any transit.
5. **Nearby & Background Eclipsing Binaries Ruled Out to $<10^{-6}$ Probability:** TIC v8.2 contamination is $0.24\%$ (`contratio = 0.0024`), and Gaia DR3 finds **zero stars within $38.2''$** down to $G \approx 20.5$. Centroid-detrended 2D PSF difference imaging across 6 clean TPFs localizes the flux drop directly to TIC 38515255 ($\Delta\mathrm{RA} = -4.8'' \pm 2.4''$, $\Delta\mathrm{Dec} = -8.3'' \pm 6.6''$; $3\sigma$ exclusion radius $\sim 21''$), with sub-millipixel flux-weighted centroid shifts ($<0.08\ \mathrm{mpix}$, $<1\sigma$) in clean epochs. At high Galactic latitude ($b=-42.2^\circ$), the expected chance alignment of a background EB bright enough to mimic the signal ($T \le 18.33$, $\Delta T \le 7.72$) inside $r<1''$ is $\sim 3.7 \times 10^{-7}$.
6. **Astrophysical Self-Consistency & Stellar Binary Exclusion:** Independent empirical host parameters from Gaia DR3 parallax ($d = 59.432 \pm 0.046\ \mathrm{pc}$) and 2MASS $K_s = 8.764 \pm 0.024$ via Mann et al. (2015, 2019) give $R_\star = 0.631 \pm 0.019\ R_\odot$, $M_\star = 0.613 \pm 0.015\ M_\odot$, and $\rho_\star = 3.43\ \mathrm{g\ cm^{-3}}$. The resulting theoretical central circular transit duration is **$T_{14}(b=0, e=0) = 7.05 \pm 0.25\ \mathrm{hr}$**, matching the observed **$6.94\text{--}7.24\ \mathrm{hr}$**. A flat-bottomed U-shaped transit is favored over a V-shaped grazing eclipse by $\Delta\chi^2 = -30.0$ ($5.5\sigma$), and grazing impact parameters ($b > 0.85$) are ruled out at $>7\sigma$ ($\Delta\chi^2 = +48\text{ to }+99$). Gaia DR3 radial velocities ($-22.38 \pm 0.31\ \mathrm{km\ s^{-1}}$ across 36 transits over $987.4\ \mathrm{d}$, $\mathrm{RV\ p\text{-}value} = 0.099$), astrometry ($\mathrm{RUWE} = 0.890$, `ipd_frac_multi_peak = 0`), single-star CMD position ($M_G = 7.506$ at $BP-RP = 1.537$), AllWISE colors ($W1-W2 = -0.032$), odd/even consistency ($-0.82\sigma$), and absence of any secondary eclipse ($+17 \pm 37\ \mathrm{ppm}$ at $\phi=0.5$) rule out eclipsing binary and equal-mass companion scenarios.
7. **Honest Caveat (Why "Likely Real / Strong Candidate" Rather Than 100% Confirmed):** Because TIC 38515255 exhibits $\sim 365\ \mathrm{ppm}$ ($\ell \sim 1.1\ \mathrm{d}$) correlated stellar spot/granulation noise with heavy non-Gaussian tails in FFI sectors ($\mathrm{STD}/\mathrm{MAD} = 1.25$), a blind 20–200 d GP-whitened search across ~4 million period-phase trials reaches extreme inverted-light-curve noise peaks of $\mathrm{GP\ SNR} = 6.54$ (compared to $6.84$ for the candidate on a coarse 0.10 d grid, rising to **$8.71\sigma$** at exact limb-darkened phase). Furthermore, no speckle/AO imaging yet exists on ExoFOP to close the final $<0.15''$ faint hierarchical-EB ($5 < \Delta T < 7.7\ \mathrm{mag}$) window. **Consequently, the candidate passes every photometric, pixel-level, and archival vetting test as a high-confidence habitable-zone terrestrial planet ($R_p = 1.37 \pm 0.09\ R_\oplus$, $S = 0.54\ S_\oplus$, $T_{\rm eq} \approx 219\ \mathrm{K}$), and can be definitively confirmed upon release of TESS Sector 99 ($k=+2$, BTJD $4054.34$, 2026-01-13) plus a single southern speckle observation (SOAR/Zorro).**

---

## 1. Host Star & Archival Audit

### 1.1 Catalog Status & Prior Literature
- **Identifiers:** TIC `38515255`, Gaia DR3 `4676732787026127104`, TYC `8868-00768-1`, 2MASS `J04102752-6210451`, AllWISE `J041027.58-621044.4`, UCAC4 `140-003807`, APASS `29805054`.
- **Exoplanet / Alert Databases:** **Not a known TOI, CTOI, or confirmed planet** on ExoFOP-TESS (0 TOIs, 0 CTOIs, 0 imaging, 0 spectroscopy, 0 user files) or the NASA Exoplanet Archive (`toi` and `pscomppars` tables return 0 rows).
- **MAST SPOC Data Validation (DV):** Across all 27 SPOC 2-minute sectors, SPOC has generated **0 DV reports / TCEs** (unsurprising, since single-sector SPOC searches cannot trigger on a 142.8-day period with at most 1 transit per sector, and a ~400 ppm single transit has single-event $\mathrm{SNR} \sim 3\text{--}5$, below the SPOC MES threshold of 7.1).
- **Literature Search:** arXiv returns **0 papers** mentioning TIC 38515255 or TYC 8868-00768-1.

### 1.2 Independent Host Star Characterization (Gaia DR3 + 2MASS + AllWISE + TIC v8.2)
Using Gaia DR3 astrometry (`parallax = 16.8259 ± 0.0130 mas`, $\mathrm{S/N}=1297$, $d = 59.432 \pm 0.046\ \mathrm{pc}$, $\mathrm{DM}=3.8701\ \mathrm{mag}$) together with 2MASS $K_s = 8.764 \pm 0.024\ \mathrm{mag}$ ($M_{K_s} = 4.8939\ \mathrm{mag}$) and the empirical $M_{K_s}$–radius (Mann et al. 2015) and $M_{K_s}$–mass (Mann et al. 2019) relations, we derive independent host parameters that agree tightly with TIC v8.2:

| Parameter | TIC v8.2 | Gaia DR3 / Empirical (Mann+15,19) | Diagnostic Significance |
|---|---|---|---|
| RA, Dec (J2016.0 / Gaia DR3) | $62.614703^\circ, -62.179174^\circ$ (J2000) | $62.615055^\circ, -62.178958^\circ$ | Galactic $(l, b) = (274.19^\circ, -42.19^\circ)$ (sparse field) |
| Proper Motion ($\mu_\alpha^*, \mu_\delta$) | $+37.02, +48.63\ \mathrm{mas\ yr^{-1}}$ | $+37.097 \pm 0.019, +48.658 \pm 0.015\ \mathrm{mas\ yr^{-1}}$ | Total $61.1\ \mathrm{mas\ yr^{-1}}$; DR2–DR3 PM diff $<1.4\sigma$ (no PM anomaly) |
| Distance $d$ | $59.53 \pm 0.11\ \mathrm{pc}$ | $59.432 \pm 0.046\ \mathrm{pc}$ | Ultra-precise parallax ($\mathrm{S/N} = 1297$) |
| Magnitudes | $T = 10.616$, $V = 11.487$, $B = 13.398$ | $G = 11.376$, $BP-RP = 1.537$, $M_G = 7.506$ | Sits directly on the single-star K6V main sequence |
| Infrared Photometry | $J=9.614, H=8.902, K_s=8.764$ | $W1=8.704, W2=8.736$ ($W1-W2 = -0.032$) | Zero IR excess; rules out unresolved red/warm companion |
| $T_{\rm eff}$ | $4203 \pm 171\ \mathrm{K}$ | $3974\ \mathrm{K}$ (GSP-Spec; $[\mathrm{M/H}]=-0.38$) | Mid/late K dwarf (K6V–K7V) |
| Stellar Radius $R_\star$ | $0.626 \pm 0.081\ R_\odot$ | $0.631 \pm 0.019\ R_\odot$ ($0.618\ R_\odot$ at $[\mathrm{Fe/H}]=-0.38$) | $3\%$ empirical precision; matches TIC v8.2 to $<1\%$ |
| Stellar Mass $M_\star$ | $0.660 \pm 0.083\ M_\odot$ | $0.613 \pm 0.015\ M_\odot$ | $2.5\%$ empirical precision |
| Stellar Density $\rho_\star$ | $3.78\ \mathrm{g\ cm^{-3}}$ ($2.68\ \rho_\odot$) | $3.43 \pm 0.32\ \mathrm{g\ cm^{-3}}$ | Predicts $T_{14}(b=0, e=0) = 7.05 \pm 0.25\ \mathrm{hr}$ |
| Gaia DR3 Binarity Metrics | `contratio = 0.0024` | `RUWE = 0.890`, `ipd_frac_multi_peak = 0`, `non_single_star = 0` | Clean single-star PSF; `ipd_gof_harmonic_amplitude = 0.0114` |
| Gaia DR3 Radial Velocity | — | $-22.38 \pm 0.31\ \mathrm{km\ s^{-1}}$ ($N=36$, $\Delta t=987.4\ \mathrm{d}$) | `rv_renormalised_gof = 0.759`, $p_{\chi^2} = 0.099$ (no stellar binary!) |

**Stellar Rotation & Variability:** A Lomb-Scargle periodogram of all 39 sectors reveals low-amplitude rotational spot modulation at $P_{\rm rot} \approx 6.3\text{--}12.7\ \mathrm{d}$ with peak-to-peak amplitude $\sim 0.1\text{--}0.3\%$ ($\sim 365\ \mathrm{ppm}$ RMS on $\sim 1.1\ \mathrm{d}$ timescales). No eclipsing binary or ellipsoidal modulation is present.

---

## 2. Complete TESS Photometric Coverage & Per-Epoch Transit Analysis

TIC 38515255 lies near the Southern Continuous Viewing Zone (SCVZ) and was observed in **39 TESS sectors** between July 2018 and November 2025:
- **SPOC 120s (27 sectors):** 1, 2, 3, 4, 5, 7, 8, 11, 12, 27, 28, 29, 30, 31, 32, 34, 35, 37, 38, 39, 88, 89, 90, 93, 94, 95, 96.
- **TESS-SPOC 200s FFI (9 sectors):** 61, 62, 63, 64, 65, 66, 67, 68, 69.
- **QLP FFI (3 sectors beyond SPOC/TESS-SPOC + overlap across Cycles 1–7):** 97, 98 (plus S01–S96).
- **Latest MAST availability:** Sector 98 ends at BTJD $4045.90$ (just 8.5 days prior to epoch $k=+2$ at BTJD $4054.34$ in Sector 99, which is not yet publicly released on MAST).

Across this 7.3-year baseline (BTJD 1325.3–4045.9), **9 predicted transits** fall within TESS sector footprints. One epoch (**$k=-15$, Sector 12, BTJD 1626.96**) was completely flagged by SPOC (`QUALITY = 12288`, Earthshine/straylight); direct background-subtracted TPF aperture photometry has degraded noise ($\mathrm{OOT\ RMS}=1877\ \mathrm{ppm}$, measured depth $+55 \pm 127\ \mathrm{ppm}$, uninformative). All **8 remaining epochs** have clean `QUALITY == 0` photometry across **two cameras (Cam 3 & Cam 4)** and **all four CCDs (CCDs 1–4)**:

| Epoch $k$ | Sector (Cam.CCD) | Pipeline / Cadence | Predicted BTJD (UTC Date) | Dist. to Gap / Desat | Local-Poly SPOC Depth (ppm) | **GP-Marginalized Depth (ppm)** | **GP SNR** | Independent QLP Depth (ppm) |
|---:|---:|---|---|---|---:|---:|---:|---:|
| $-17$ | S01 (C4.1) | SPOC 120s | 1341.38 (2018-08-10) | $41.3\ \mathrm{h}$ / $+19.4\ \mathrm{h}$ | $+165.2 \pm 92.4$ | **$+304.4 \pm 143.3$** | **$+2.12$** | $+581.3 \pm 98.3$ |
| $-15$ | S12 (C4.4) | SPOC 120s | 1626.96 (2019-05-23) | Straylight (`Q=12288`) | *Masked by SPOC* | *Masked (TPF $+55\pm127$)* | — | *Masked* |
| $-12$ | S27 (C4.1) | SPOC 120s | 2055.33 (2020-07-24) | $116.8\ \mathrm{h}$ / $-9.3\ \mathrm{h}$ | $+330.2 \pm 93.2$ | **$+376.5 \pm 138.4$** | **$+2.72$** | $+296.4 \pm 114.4$ |
| $-11$ | S32 (C4.2) | SPOC 120s | 2198.12 (2020-12-14) | $46.6\ \mathrm{h}$ / none | $+364.2 \pm 91.4$ | **$+397.8 \pm 126.6$** | **$+3.14$** | $+404.7 \pm 95.7$ |
| $-10$ | S38 (C4.4) | SPOC 120s | 2340.91 (2021-05-06) | $113.6\ \mathrm{h}$ / $-21.2\ \mathrm{h}$ | $+628.2 \pm 88.2$ | **$+621.2 \pm 132.4$** | **$+4.69$** | $+574.8 \pm 100.8$ |
| $-5$ | S64 (C4.4) | TESS-SPOC 200s | 3054.86 (2023-04-20) | $5.1\ \mathrm{h}$ (1-sided) / $+10.3\ \mathrm{h}$ | $+200.6 \pm 96.2$ | **$+204.9 \pm 149.6$** | **$+1.37$** | *Not in QLP* |
| $-4$ | S69 (C3.4) | TESS-SPOC 200s | 3197.65 (2023-09-10) | $54.4\ \mathrm{h}$ / none | $+595.6 \pm 88.5$ | **$+390.8 \pm 122.8$** | **$+3.18$** | $+539.9 \pm 93.9$ |
| $0$ | S90 (C4.3) | SPOC 120s | 3768.82 (2025-04-03) | $9.9\ \mathrm{h}$ / $-10.0\ \mathrm{h}$ | $+445.2 \pm 89.5$ | **$+401.2 \pm 140.3$** | **$+2.86$** | $+430.7 \pm 94.3$ |
| $+1$ | S96 (C3.4) | SPOC 120s | 3911.61 (2025-08-24) | $58.3\ \mathrm{h}$ / none | $+334.9 \pm 86.2$ | **$+501.8 \pm 120.8$** | **$+4.15$** | $+368.9 \pm 76.6$ |
| **ALL 8** | **Cam 3 & 4** | **SPOC + T-SPOC** | **2018–2025 (18 cycles)** | **Zero in-transit dumps** | **$+389.5 \pm 32.0$ ($12.17\sigma$)** | **$+409.6 \pm 47.1$** | **$+8.70\sigma$** | **$+454.3 \pm 35.7$ ($12.72\sigma$, 7 ep)** |

**Key Photometric Findings:**
- **Constant Depth Across All 8 Epochs:** Under exact GP error bars, the reduced chi-square for a constant depth across all 8 epochs is **$\chi^2_{\rm red} = 0.81$ ($\mathrm{dof}=7$)** — statistically indistinguishable from a strictly constant planetary transit depth.
- **Zero Single-Outlier Dominance:** Removing the deepest epoch (S38) still yields **$\mathrm{GP\ LOO\ SNR} = +7.25\sigma$** (and using only the 6 SPOC 2-minute epochs yields **$+440.1 \pm 54.3\ \mathrm{ppm}$, $\mathrm{GP\ SNR}=+8.11\sigma$**).
- **Strict Out-of-Sample Temporal Split Validation:**
  - *Train on Cycles 1–5 (2018–2023, 6 epochs S01–S69):* $P = 142.7886\ \mathrm{d}$, $T_0 = 3768.7996\ \mathrm{BTJD}$, depth $= +398.9 \pm 54.7\ \mathrm{ppm}$ ($\mathrm{GP\ SNR} = +7.29\sigma$).
  - *Zero-free-parameter blind prediction on Cycle 7 (2025, S90 & S96):* S90 $= +424.0 \pm 138.2\ \mathrm{ppm}$ ($+3.07\sigma$), S96 $= +352.7 \pm 120.0\ \mathrm{ppm}$ ($+2.94\sigma$); **combined blind test $= +383.3 \pm 90.6\ \mathrm{ppm}$ ($\mathrm{GP\ SNR} = +4.23\sigma$, $p = 1.16 \times 10^{-5}$)**.
  - *Equal 3.5-year split:* Half 1 (2018–2021, 4 epochs) $= +429.9 \pm 67.4\ \mathrm{ppm}$ ($+6.38\sigma$); Half 2 (2023–2025, 4 epochs) $= +390.1 \pm 65.9\ \mathrm{ppm}$ ($+5.92\sigma$).
- **Odd vs. Even Transits:** Odd epochs ($k=-17,-11,-5,+1$): $+370.9 \pm 66.8\ \mathrm{ppm}$; Even epochs ($k=-12,-10,-4,0$): $+447.9 \pm 66.5\ \mathrm{ppm}$; difference $= -77.0 \pm 94.2\ \mathrm{ppm}$ ($-0.82\sigma$, fully consistent).
- **Sub-Multiples & True Orbital Period:** Intermediate epochs at $P/2$ ($k+0.5$, 6 epochs: $+17.0 \pm 37.0\ \mathrm{ppm}$, $+0.46\sigma$), $P/3$ (11 epochs), and $P/4$ (12 epochs) show no consistent transits, confirming $P \approx 142.79\ \mathrm{d}$ (not an alias or sub-harmonic).
- **All-Phase Secondary Eclipse Scan:** Scanning 981 orbital phases ($\phi \in [0.01, 0.99]$) after masking 3 isolated FFI scattered-light glitches ($>1000\ \mathrm{ppm}$ in S63/S68/S69) reveals no consistent eccentric secondary eclipse.

---

## 3. Pixel-Level Forensics, Difference Imaging & Control Star Tests

### 3.1 Same-CCD Bright Control Stars (Spacecraft/Systematics Check)
To rule out common-mode detector, straylight, thermal, or attitude systematics coinciding with the 8 transit times, we measured the exact local-polynomial depth at the exact same epochs in **5 bright neighbor stars ($T = 9.32\text{--}10.07$, within $0.4^\circ$, same TESS camera/CCD)** using QLP:

| Control Star | $T_{\rm mag}$ | Overlapping Epochs | Combined Depth (ppm) | SNR |
|---|---:|---:|---:|---:|
| TIC 38507920 | 9.32 | 7 | $-6.3 \pm 19.1$ | $-0.33$ |
| TIC 38519172 | 9.57 | 7 | $-2.9 \pm 21.5$ | $-0.13$ |
| TIC 38519146 | 9.60 | 7 | $-21.5 \pm 20.9$ | $-1.03$ |
| TIC 38470344 | 9.90 | 6 | $+83.6 \pm 27.6$ | $+3.03$ |
| TIC 38510138 | 10.07 | 7 | $-98.3 \pm 33.4$ | $-2.94$ |
| **Control Mean** | — | — | **$-9.1\ \mathrm{ppm}$** | **Null** |
| **TIC 38515255 (Target)** | **10.62** | **7** | **$+454.3 \pm 35.7$** | **$+12.72$** |

No common-mode spacecraft or CCD systematic exists at these epochs.

### 3.2 Target Pixel File (TPF) Difference Imaging & Centroid Localization
We downloaded all 8 SPOC/TESS-SPOC TPFs (`11×11` pixels) and performed pixel-by-pixel regression detrending against `[1, dt, dt^2, pos_corr1, pos_corr2]` (removing spacecraft pointing drift and jitter in S01, S64, and S90), projected every pixel's flux drop onto sky coordinates $(\Delta\mathrm{RA}, \Delta\mathrm{Dec})$ via each sector's WCS, and fit 2D Gaussian PSFs to both the out-of-transit star and the difference image:

- **2D Sky-Coordinate Difference-Image Stack Across All 8 Sectors:** Peaks directly on **TIC 38515255** ($\mathrm{stacked\ SNR} = +15.97$, mean $\Delta F = +3.20\ \mathrm{e^-\ s^{-1}}$). Every surrounding TIC star with $T < 17.5$ within $180''$ shows null flux drop (e.g., nearest bright neighbors TIC 38515254 at $43.5''$ [$T=17.20$]: $\mathrm{SNR}=+0.92$, $\Delta F = +0.04\ \mathrm{e^-\ s^{-1}}$; TIC 38515252 at $66.2''$ [$T=15.73$]: $\mathrm{SNR}=-1.34$, $\Delta F = -0.04\ \mathrm{e^-\ s^{-1}}$; TIC 38515249 at $88.5''$ [$T=17.12$]: $\mathrm{SNR}=+1.17$, $\Delta F = +0.03\ \mathrm{e^-\ s^{-1}}$).
- **Sub-Pixel 2D PSF Difference-Image Centroid Fit (6 Clean Sectors S01, S27, S32, S38, S69, S96):**
  - $\Delta\mathrm{RA} = -4.81'' \pm 2.38''$, $\Delta\mathrm{Dec} = -8.34'' \pm 6.58''$ (total offset $9.6''$, consistent with $0''$ at $2.4\sigma$; **$3\sigma$ off-target exclusion radius $\approx 21''$**, well inside the nearest Gaia DR3 neighbor at $38.2''$).
  - Individual highest-SNR clean epochs center tightly on TIC 38515255: S01 ($3.4''$), S38 ($6.3''$), S69 ($3.3''$), S96 ($9.1''$).
- **Flux-Weighted In-Transit Centroid Shifts:** After detrending against `pos_corr1/2`, clean epochs show zero centroid shift: S32 ($\Delta x=-0.02\pm0.07, \Delta y=-0.03\pm0.07\ \mathrm{mpix}$), S38 ($-0.05\pm0.08, +0.02\pm0.08\ \mathrm{mpix}$), S69 ($-0.08\pm0.07, +0.08\pm0.08\ \mathrm{mpix}$), S90 ($+0.04\pm0.07, +0.04\pm0.08\ \mathrm{mpix}$), S96 ($-0.06\pm0.07, -0.04\pm0.07\ \mathrm{mpix}$).
- **Multi-Aperture Depth Invariance (QLP SML / OPT / LAG):** Across S01, S27, S32, S38, S69, and S90, QLP depths are invariant across Small ($+425\ \mathrm{ppm}$), Optimal ($+432\ \mathrm{ppm}$), and Large ($+448\ \mathrm{ppm}$) apertures, confirming an on-target source.

*(Forensic note on S01, S64, S90 raw TPF apertures: Raw un-detrended 1×1 peak pixels in S64 and S90 show PSF focus/breathing dipoles before/after nearby orbit downlink gaps, which vanish cleanly in full-aperture PDCSAP/QLP photometry and after `pos_corr` + GP detrending. Excluding S64 entirely leaves 7 clean epochs at $\mathrm{GP\ SNR} = +8.31\sigma$, and excluding S64+S90 leaves 6 clean 2-sided epochs at $\mathrm{WN\ SNR} = +11.11\sigma$.)*

---

## 4. Correlated Noise (Red Noise) & Inverted Light Curve Stress Test

Because TIC 38515255 is an active K6V dwarf with spot variability, a rigorous audit **must** test whether correlated stellar noise + look-elsewhere search trials can mimic the candidate:

1. **Empirical Red-Noise Calibration:** Sliding our unattenuated local-polynomial 7.24-hr box across 2,719 independent windows in all 39 sectors reveals symmetric heavy-tailed stellar variability ($\mathrm{MAD} = 161.9\ \mathrm{ppm}$, $\mathrm{STD} = 284.3\ \mathrm{ppm}$ vs. white-noise $\sigma_{\rm WN}=91.6\ \mathrm{ppm}$; red-noise inflation factor $1.74\times$ in MAD). Learning a **Matérn-3/2 GP** directly on 20 clean 6-day out-of-transit chunks ($A_{\rm GP}=365.1\ \mathrm{ppm}$, $\ell_{\rm GP}=1.088\ \mathrm{d}$, $\sigma_{\rm WN,30m}=345.9\ \mathrm{ppm}$) accurately whitens the light curve (empirical GP $z$-score $\mathrm{MAD}=1.056$, $\mathrm{median}=-0.002$; remaining heavy-tail kurtosis from FFI sectors gives $\mathrm{STD}=1.320$).
2. **Normal vs. Inverted Light Curve (Anti-Transit) Comparison:**
   - Under the exact GP-marginalized likelihood, **every top competing red-noise impostor from polynomial/BLS searches collapses**, while the candidate stands out cleanly:
     - **Candidate ($P=142.7907\ \mathrm{d}$, exact $T_0$):** $\mathrm{GP\ SNR} = +8.54\sigma$ ($+8.71\sigma$ refined), $\mathrm{GP\ LOO} = +7.25\sigma$, $\chi^2_{\rm red} = 0.75\text{--}0.81$, $N(<0)=0$.
     - **Top polynomial impostors re-evaluated under GP:** Normal `P=53.42 d` ($\mathrm{GP\ LOO}=+0.58\sigma$, $\chi^2_{\rm red}=31.0$); Normal `P=97.37 d` ($\mathrm{GP\ LOO}=+1.50\sigma$); Inverted `P=45.21 d` ($\mathrm{GP\ LOO}=+2.84\sigma$, $\chi^2_{\rm red}=8.1$); Inverted `P=83.68 d` ($\mathrm{GP\ SNR}=+0.94\sigma$); Inverted `P=92.68 d` ($\mathrm{GP\ SNR}=-0.73\sigma$).
   - Even when we artificially cut the GP correlation timescale in half ($\ell_{\rm GP} = 0.54\ \mathrm{d} = 13\ \mathrm{hr}$) to aggressively absorb transit-like dips into stellar noise, the candidate remains strongly detected at **$+364.4 \pm 57.0\ \mathrm{ppm}$ ($\mathrm{GP\ SNR}=+6.39\sigma$, $2\Delta\ln\mathcal{L}=40.8$, $\chi^2_{\rm red}=0.77$)**.
   - **Important Caveat on Blind Global FAP:** In a full 4,501-period ($20\text{--}200\ \mathrm{d}$) × all-phase (~4 million trials) coarse-grid (`0.10 d`) GP-whitened blind scan across all 39 sectors (including noisier FFI sectors), non-Gaussian heavy tails allow the **inverted light curve** to reach a maximum coarse-grid peak of $\mathrm{CAL\ GP\ SNR}=6.54$ ($\mathrm{LOO}=5.39$, $\chi^2_{\rm red}=2.98$), compared to the candidate's coarse-grid $\mathrm{CAL\ GP\ SNR}=6.84$ ($\mathrm{LOO}=5.87$, $\chi^2_{\rm red}=0.64$) — which rises to **$8.71\sigma$** at exact limb-darkened phase. Thus, while the candidate outperforms every inverted-light-curve noise peak in GP SNR, LOO SNR, depth consistency ($\chi^2_{\rm red}=0.64\text{--}0.81$), and blind 2025 out-of-sample replication ($p=1.16\times10^{-5}$), its trial-adjusted blind global significance is $\sim 4\text{--}5\sigma$ rather than $>10\sigma$, motivating one additional independent transit observation for ironclad confirmation.

---

## 5. Transit Modeling, Physical Parameters & Astrophysical Blend Limits

### 5.1 Transit Shape & Physical Consistency
- **U-Shape vs. V-Shape:** Fitting a free trapezoid to the 7 clean epochs yields $T_{14} = 7.52\ \mathrm{hr}$, $T_{23}/T_{14} = 0.850$, favoring a **flat-bottomed planetary U-shape** over a grazing V-shape ($T_{23}/T_{14}=0$) by **$\Delta\chi^2 = -30.01$ ($5.5\sigma$)**. High-resolution 20-minute phase binning shows sharp ingress near $-3.3\ \mathrm{hr}$ and sharp egress near $+3.6\ \mathrm{hr}$ with a flat floor.
- **Impact Parameter Constraint:** Fitting a quadratic limb-darkened Mandel-Agol model ($u_1=0.45, u_2=0.22$) at the physical stellar density ($a/R_\star = 155\text{--}160$) favors low impact parameter ($b \lesssim 0.4$) and rules out grazing configurations ($b > 0.85$) at $>7\sigma$ ($\Delta\chi^2 = +48\text{ to }+99$).
- **Derived Planetary Parameters** (combining GP-marginalized limb-darkened/box depth $365\text{--}410\ \mathrm{ppm}$ with Mann+2015/2019 host $R_\star = 0.631 \pm 0.019\ R_\odot$, $M_\star = 0.613 \pm 0.015\ M_\odot$, $T_{\rm eff} = 4203 \pm 171\ \mathrm{K}$):
  - **Refined Orbital Period:** $P = 142.7858 \pm 0.0005\ \mathrm{days}$ (prompt value $142.790738\ \mathrm{d}$ differs by $+0.005\ \mathrm{d}$, $\Delta(2\ln\mathcal{L}) = -10.4$)
  - **Refined Mid-Transit Epoch:** $T_0 = 3768.7680 \pm 0.0033\ \mathrm{BTJD}$
  - **Transit Duration:** $T_{14} = 6.94\ \mathrm{hr}$ (expected $b=0, e=0$: $7.05 \pm 0.25\ \mathrm{hr}$)
  - **Radius Ratio & Planet Radius:** $R_p/R_\star = 0.0198 \pm 0.0012 \implies \mathbf{R_p = 1.37 \pm 0.09\ R_\oplus}$ (rocky terrestrial super-Earth)
  - **Semi-Major Axis:** $a = 0.454 \pm 0.004\ \mathrm{AU}$ ($a/R_\star = 154.7$)
  - **Bolometric Insolation & Equilibrium Temperature:** **$S = 0.54 \pm 0.09\ S_\oplus$**, **$T_{\rm eq}(A_B=0.3) = 219 \pm 9\ \mathrm{K}$** (squarely inside the conservative Kopparapu et al. habitable zone)
  - **Expected RV Semi-Amplitude:** $K_{\rm RV} \approx 0.28\text{--}0.34\ \mathrm{m\ s^{-1}}$ (assuming $M_p \approx 2.5\text{--}3.0\ M_\oplus$)

### 5.2 Remaining Astrophysical False-Positive Channels
- **On-Target Eclipsing Binary / Grazing EB:** **Ruled out** by Gaia DR3 RVs (36 epochs over $987.4\ \mathrm{d}$, $\sigma_{\rm RV} = 0.31\ \mathrm{km\ s^{-1}}$, $p_{\chi^2} = 0.099$, excluding any companion $M \gtrsim 50\ M_{\rm Jup}$ at $P=142.8\ \mathrm{d}$), flat-bottomed U-shaped transit ($\Delta\chi^2 = -30$), and absence of secondary eclipses or odd/even differences.
- **Nearby Eclipsing Binary (NEB, $1'' < r < 180''$):** **Ruled out** by Gaia DR3 (zero sources within $38.2''$ down to $G \approx 20.5$), TPF difference-image localization ($3\sigma$ radius $\sim 21''$), sub-millipixel centroid stability, and QLP multi-aperture invariance.
- **Background Eclipsing Binary (BEB, $r < 1''$):** Any blended EB producing a $410\ \mathrm{ppm}$ diluted dip must be brighter than $\Delta T \le 7.72\ \mathrm{mag}$ ($T \le 18.33$, $G \le 19.10$). From the measured local Gaia density at $b=-42.2^\circ$ ($3$ stars with $G<19.2$ within $90''$, $\rho = 1.18\times10^{-4}\ \mathrm{arcsec}^{-2}$), the expected number of chance-aligned background stars inside $r<1''$ is $3.7\times10^{-4}$, and for an EB with $P\sim143\ \mathrm{d}$ ($\lesssim 10^{-3}$ occurrence), the BEB probability is **$\sim 3.7\times10^{-7}$**.
- **Faint Bound Hierarchical Eclipsing Binary (HEB, $r < 0.15''$, $5 < \Delta T < 7.7\ \mathrm{mag}$):** Gaia DR3 `RUWE = 0.890`, `ipd_frac_multi_peak = 0`, single-star CMD position, and `W1-W2 = -0.032` rule out bright/equal-mass bound companions, leaving only a low-probability ($\lesssim 10^{-3}$) ultra-faint close-in M-dwarf HEB window that requires speckle/AO imaging to formally close.

---

## 6. Recommended Follow-Up to Achieve Definitive Confirmation

1. **Immediate Archival Confirmation — TESS Sector 99 ($k = +2$):** The next transit occurred on **2026-01-13 ~20:07–21:34 UTC** (refined BTJD `4054.339`, prompt BTJD `4054.399`), just 8.5 days after Sector 98 ended. Extracting TIC 38515255 as soon as Sector 99 FFIs/SPOC light curves release on MAST provides a **100% blind, zero-free-parameter 9th transit test**.
2. **High-Resolution Speckle/AO Imaging:** A single southern speckle observation (SOAR HRCam or Gemini-South Zorro) at $T=10.6$ will reach $\Delta m \approx 5\text{--}7\ \mathrm{mag}$ down to $0.05''\text{--}0.1''$, formally closing the faint HEB/BEB blend space and enabling formal statistical validation (`TRICERATOPS`/`VESPA` $\mathrm{FPP} \ll 10^{-3}$).
3. **Targeted Space-Based Transit Photometry (CHEOPS / Future TESS / PLATO):** Given $V=11.49$ and $K_{\rm RV} \sim 0.3\ \mathrm{m\ s^{-1}}$ (below current RV detectability on a spotted K6V star), space-based transit follow-up at upcoming epochs — **$k=+3$: 2026-06-05 14:58 UTC (BTJD 4197.124)**, **$k=+4$: 2026-10-26 09:49 UTC (BTJD 4339.910)**, **$k=+5$: 2027-03-18 04:40 UTC (BTJD 4482.695)** — will independently confirm the transit at $>10\sigma$ and pin down $R_p$ and $b$ to high precision.
