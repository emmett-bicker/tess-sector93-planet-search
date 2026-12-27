# TIC 38515255 | Independent audit of the 142.79-day signal

**17 December 2026 UTC · Disposition — credible planet candidate, unvalidated**

**I favor a transiting planet around TIC 38515255. I would retain it for follow-up and would not announce a discovery.** Seven usable TESS events spanning seven years show a consistent loss of about **0.039%** of the light. Pixel measurements favor the target over the known neighbors. New Gaia DR4 astrometry and radial velocities strongly disfavor an ordinary stellar eclipsing companion to the target. I found no specific false-positive source that explains all these observations.

Two alternatives remain material. A faint eclipsing system very close to the target could mimic the profile. Also, searches over many periods in these data sometimes produce a comparably strong peak from unrelated fluctuations. No second observatory supplied a transit detection precise enough to distinguish those possibilities. **A confirmed planet, a measured terrestrial composition and a claim of habitability would all go beyond the evidence.**

| Question | Finding |
|---|---|
| Does the supplied prediction work? | Yes. Seven usable windows give positive depths. The corrected-flux mean is **385 ± 52 ppm** with an empirical noise allowance. |
| Is the period unique? | A joint search recovered 142.786 days as its highest peak. Individual reductions have competing peaks. Extra eclipses expected at simple shorter periods are missing. |
| Where is the lost light? | The joint difference-image fit peaks about 5″ northeast of the star. The target is compatible with the fit. The closest Gaia neighbor lies 12″ southeast and is too faint at its catalog brightness. |
| Could the bright star itself be an eclipsing binary? | Very unlikely for an ordinary stellar companion. A blend whose eclipses occur on another star evades much of this test. |
| If it is a planet, what kind? | About **1.36 Earth radii**, **0.47 AU**, **0.51 times Earth's irradiance** with the adopted stellar parameters. A rocky planet in the model habitable zone is plausible. |
| How confident? | Strong evidence at the specified times, weaker evidence after searching many periods. No defensible planet probability or formal statistical validation from these tests. |

![Seven-event TESS fold, with a model and the supplied duration shaded](results/fold.png)

## 1. Target identity and scope

I used the supplied prediction without optimizing it for the primary depth test. Quoted ± values are estimated one-standard-error uncertainties unless otherwise specified. With integer cycle **n**, the midpoint is **BTJD = 3768.817600 + 142.790738 n**. BTJD means BJD on the TDB scale minus 2,457,000. The reference midpoint is BJD 2460768.817600. The full window is 7.24 hours, so each half is 0.150833 day. Positive depths below indicate dimming. One part per million (ppm) is 0.0001%.

At RA 62.614703°, Dec −62.179174° the [TESS Input Catalog v8.2](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=IV/39/tic82&-c=62.614703%20-62.179174&-c.rs=120&-out.all) gives TIC 38515255, T = 10.616. Identifiers include 2MASS J04102752−6210451, TYC 8868-00768-1 and Gaia DR3/DR4 **4676732787026127104**. The [Gaia DR4](https://gea.esac.esa.int/archive/) position at 2017.5 is 62.615088°, −62.178938°. The approximately 1.07″ shift from J2000 agrees with proper motion (+37.00, +48.65) mas/yr in east and north. These are the same star. The DR4 parallax is 16.7543 ± 0.0050 mas before the catalog's tentative bias correction, placing it about 60 pc away.

**What was checked.** I queried the public archives by identity and position, downloaded time series, pixel data and catalog records, and repeated the measurements. The [file inventory](results/manifest.csv) gives inputs, checksums and product links where available. This is an audit of accessible public evidence through the date above. No search can guarantee coverage of every archive, unnamed candidate or unpublished observation.

- The [ExoFOP target record](https://exofop.ipac.caltech.edu/tess/target.php?id=38515255), its [JSON](https://exofop.ipac.caltech.edu/tess/target.php?id=38515255&json), and the [TOI](https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv) and [community TOI](https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv) lists contained no candidate for this TIC. ExoFOP showed no follow-up files. Of 8,183 TOIs and 5,139 CTOIs, none had a listed period within 0.01 day of P, 0.005 day of P/2 or 0.02 day of 2P. This screens only listed objects with periods.
- The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+toi+where+tid=38515255&format=csv) TOI query returned no row. Its planetary systems table and [Extrasolar Planets Encyclopaedia](https://exoplanet.eu/catalog/) had no planet within 3′. I found no target-specific discovery, confirmation or rejection by searching the TIC, Gaia and 2MASS identifiers and period. The [MAST](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) target product list returned no SPOC data-validation report for this TIC. None of these absences decides the nature of a new signal.
- The [TESS eclipsing binary catalog](https://tessebs.villanova.edu/38515255) did not include the TIC. [VSX](https://www.aavso.org/vsx/index.php?view=api.list&ra=62.614703&dec=-62.179174&radius=0.2&format=json) had no entry in the immediate aperture, and the [ASAS-SN variable catalog](https://asas-sn.osu.edu/variables?ra=62.614703&dec=-62.179174&radius=10&show_without_class=true&show_non_periodic=true) returned none within 10′. Gaia DR4's eclipsing-binary table contained only three systems within 0.5°, all over 20′ away with periods under one day. The Gaia planetary-transit, exoplanet-candidate, two-body orbit and multiplicity tables returned no target entry. Gaia flags variability as **POSSIBLE**, with no best class.
- The different TESS pipelines share the detector exposures. Even the full-frame images overlap the short exposures. They test sensitivity to processing, and their significances cannot be multiplied. The other missions and ground instruments below provide genuinely independent measurements. Catalogs that ingest one another also share evidence.

## 2. Every TESS opportunity

I combined the [TESSCut footprint query](https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=62.614703&dec=-62.179174), [MAST products](https://archive.stsci.edu/missions-and-data/tess/data-products), [sector dates](https://heasarc.gsfc.nasa.gov/docs/tess/sector.html) and TESS-point geometry. I found light curves in **39 sectors**. These were 1–5, 7–9, 11–12, 27–32, 34–35, 37–39, 61–69, 88–90 and 93–98. Sector 9 is a detector-edge QLP extraction absent from the cutout list. The primary search used 27 two-minute SPOC curves, nine 200-second [TESS-SPOC](https://archive.stsci.edu/hlsp/tess-spoc) curves in 61–69, and [MIT QLP](https://archive.stsci.edu/hlsp/qlp) for 9, 97 and 98. There were 533,411 finite quality-zero measurements in this combination. See the [sector windows](results/windows_pdc.csv) and [QLP windows](results/windows_qlp.csv).

Nine predicted midpoints fell on the detector. I inspected all nine, including the two problematic ones. Values are in ppm, rounded. The first uncertainty is the local white-noise estimate. The next column gives the error used for combining the seven events.

| n | Sector, camera/CCD | Predicted BTJD | In box¹ | Corrected flux | Adopted error | SAP | QLP | Custom FFI² |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|
| −17 | 1, 4/1 | 1341.375054 | 216 | 288 ± 104 | 129 | 511 | 472 | 537 |
| −15 | 12, 4/4 | 1626.956530 | 0 | unavailable | excluded | 168 flagged | — | 369 |
| −12 | 27, 4/1 | 2055.328744 | 217 | 277 ± 108 | 158 | 226 | 234 | 399 |
| −11 | 32, 4/2 | 2198.119482 | 217 | 363 ± 106 | 110 | 343 | 395 | 494 |
| −10 | 38, 4/4 | 2340.910220 | 218 | 564 ± 98 | 136 | 471 | 343 | 562 |
| −5 | 64, 4/4 | 3054.863910 | 126 | 876 ± 111 | excluded | 1,475 | inadequate | 907 |
| −4 | 69, 3/4 | 3197.654648 | 131 | 441 ± 96 | 476 | 429 | 499 | 475 |
| 0 | 90, 4/3 | 3768.817600 | 217 | 463 ± 104 | 117 | 111 | 376 | 196 |
| +1 | 96, 3/4 | 3911.608338 | 218 | 328 ± 95 | 129 | 279 | 81 | 250 |

¹ Finite, quality-zero primary measurements. SAP is simple aperture photometry. Corrected flux is PDCSAP. QLP uses KSPSAP or DET_FLUX according to sector.  
² My aperture sum on [TESSCut](https://mast.stsci.edu/tesscut/) images with a three-pixel radius. Product-specific masks and cadences differ. [Full measurements](results/events.csv) · [Alternate pipelines](results/pipelines.csv) · [Aperture dependence](results/ffi.csv)

![Individual TESS events and the quality-compromised cases](results/events.png)

**No missing clean transit was found.** From first light through this audit, cycles −16, −14, −13, −9 through −6, −3 through −1, and +2 through +4 lack target coverage. In particular, Sector 98 ends at BTJD 4045.90, about 8.50 days before the January 2026 prediction. The target is outside the relevant 2026 pointings including sectors 99, 104 and 109. Lack of a dip in a gap supplies no evidence either way.

### Data quality and reduction choices

For each primary event I fitted a straight line to the local normalized flux from 0.18 to 0.70 day on either side, then measured the mean deficit inside the box. I excluded nonfinite and nonzero-quality data. The white-noise estimate includes baseline uncertainty. To measure time-correlated noise I moved the same box through the sector every 0.075 day, more than one day from the prediction, requiring in-box coverage of at least 80% and data on both sides. I used the larger of the local error and 1.4826 times the median absolute deviation of control depths. Adjacent controls overlap. The quoted errors are approximate, especially for nonstationary noise.

- **Sector 12** has 217 in-box two-minute samples, all with QUALITY = 12288, the sum of scattered-light and planet-search exclusions in the [MAST quality definitions](https://outerspace.stsci.edu/spaces/TESS/pages/14563420/2.0%2B-%2BData%2BProduct%2BOverview). The PDCSAP values are unavailable there. Flagged SAP gives 168 ± 135 ppm. Other reductions range from apparent brightening to a deep dip. I assign it no detection weight.
- **Sector 64** has a gap from 3055.0762 to 3055.2961 immediately after the event, a baseline step and strong motion of the image. QLP retains only seven in-box samples. A fit restricted to −0.50 to +0.21 day with a line and box gives **240 ± 156 ppm**, versus 876 ppm across the gap. Changing the aperture radius from 1.5 to 3.5 pixels changes the measured loss from 2,600 to 776 ppm. The apparently very deep event is unreliable. I did not use it to raise the significance or to claim an odd/even difference.
- **Sectors 69, 90 and 96** deserve caution. Sector 69 looks quiet locally but has large PDCSAP excursions elsewhere. The adopted 476 ppm uncertainty downweights it substantially. Sector 90 has a gap ending 0.41 day before transit and noticeable pointing effects. Its raw depth is weak. Sector 96 is weak in QLP DET_FLUX, though QLP SYS_RM_FLUX gives 243 ppm. The separate aperture sums and motion-corrected pixel fits below help assess these differences.

Across the seven retained windows, inverse-variance weighting gives **385 ± 52 ppm** for PDCSAP, **328 ± 55** for SAP and **315 ± 46** for QLP. The corrected-flux white-noise result alone would be 393 ± 38 ppm. Using full control standard deviations gives 375 ± 58 ppm. Alternative linear or quadratic baselines with half-widths of 0.45–1.30 days give average corrected depths of 351–430 ppm. Removing one sector at a time gives 355–404 ppm. The constant-depth fit has χ² = 3.46 for six degrees of freedom.

For my direct full-frame extraction I used 13 × 13 cutouts, a fixed position from the image coordinates and the mean of the fainter half of the outer pixels beyond four pixels to estimate the sky. Mean depths at radii 2, 2.5, 3 and 3.5 pixels are 368, 400, 416 and 429 ppm. Small apertures are more sensitive to motion. Other archived reductions, including TARS, TGLC, TASOC, T16 and GSFC-ELEANOR-LITE where available, show substantial scatter. For example, TARS gives apparent brightenings in 27 and 90. They are recorded in the pipeline table, without assigning them extra votes.

I applied the same QLP timing test to the 14 nearest other TIC entries brighter than T = 12 within 20′. Their mean depths over available clean windows range from −125 to +89 ppm, versus +343 ppm for the target on an unweighted basis. No comparison star repeats the full pattern. This checks a common instrumental effect, with limited sensitivity to artifacts specific to one aperture. [Control measurements](results/controls.csv)

## 3. Period, shape and false alarms

### Refitting the times and testing recurrence

I fitted a quadratic limb-darkened transit to the seven windows with BATMAN and an ensemble sampler. Each event had its own line fitted simultaneously. I averaged to 12-minute bins, integrated the model within bins, and scaled each event's local scatter using its control depths. I allowed the duration to vary independently of stellar density by fitting the projected transit speed. The circular template fixes the shape over each short window. It does not measure orbital eccentricity.

| Parameter | Median | Approximate 16th–84th percentile interval |
|---|---:|---:|
| Period, days | 142.78799 | 142.78586–142.79103 |
| Midpoint at n = 0, BTJD | 3768.7964 | 3768.7698–3768.8229 |
| First to fourth contact, hours | 7.94 | 7.14–9.19 |
| Radius ratio for an undiluted transit | 0.01997 | 0.01826–0.02174 |
| Impact parameter | 0.48 | 0.14–0.81 |

These intervals are conditional on the model and the period neighborhood under test. Period and reference time are correlated (about +0.76). I used broad uniform bounds of ±3 hours on the time at cycle −8, ±15 minutes per orbit around P, 3–12 hours on duration, 0.002–0.05 on radius ratio, and 0–0.95 on impact parameter. The adopted limb-darkening coefficients (0.45, 0.20) are representative assumptions. SAP gives 142.78906 days and 8.79 hours. The supplied ephemeris is compatible at the precision warranted here. Its six period decimals overstate the timing precision of this audit. [Model fits](results/fit.log)

**Forward check.** Using only sectors 1, 27, 32 and 38 in the local timing fit gives 142.78939 days. Extrapolating that fit to 69, 90 and 96 and measuring the boxes without recentering gives **409 ± 85 ppm** corrected, 280 ± 76 ppm SAP and 241 ± 64 ppm QLP. This is a useful temporal split. The candidate's discovery history is unknown and the early fit used the supplied cycle counts, so the later data cannot be certified as an untouched discovery test.

**Odd and even cycles.** Even cycles give 451 ± 76 ppm, odd cycles 330 ± 70 ppm. The difference is 121 ± 104 ppm, about 1.2 standard errors. There is no compelling alternation. Similar primary and secondary eclipses at twice the period could still pass this test.

**Shape.** The fold has a broad bottom, but ingress and egress are poorly resolved. I explicitly refitted larger occultors with an adjustable fraction of the total light from the eclipsed star. A radius ratio of 0.5 with about 0.22% of the light from that star and a duration of 11.6 hours fits within one unit of χ² of the small-planet template. This is a shape degeneracy, without imposing a full binary orbit, stellar-population priors or a companion luminosity relation. The shape cannot validate the candidate by itself. [Refits and temporal split](results/finalchecks.log)

### Is this an alias or a secondary eclipse?

I scanned other phases using the same duration and a stricter coverage requirement of 80% inside and 60% on **each** flank. For these scans I used control scatter per sector with a 90 ppm floor and capped each event's standardized contribution at ±4.5. At half phase, 71.395369 days away, the corrected series gives **109 ± 58 ppm** in five covered windows, SAP −2 ± 57 ppm, QLP −15 ± 67 ppm in three. These estimates are inconsistent with another set of equal-depth 385 ppm transits. Testing all additional conjunctions for P/3 through P/25 gave mean corrected depths between −40 and +52 ppm, with rounding. Those means use the unclipped additional windows, rounded to the nearest sample on the scan grid. The windows with coverage argue against a regular train at those shorter periods.

The biggest other corrected-flux peak at the supplied P is near phase 0.303. It includes a strong Sector 66 artifact. At the 43.177-day peak of the median-filtered test, relaxing the flank cut for diagnosis, the Sector 66 corrected depth is about 1,474 ppm, SAP −158 ppm and QLP 24 ppm. Near the peak at +43.31 days the combined SAP and QLP depths are both about 20 ppm. The strongest alternate QLP peak at +56.06 days has only 15 ppm in the corrected series. No convincing recurring secondary survived these checks. A faint secondary or one with a different duration remains possible. [Phase and alias tests](results/search.log) · [Cross-checks](results/checks.log) · [Individual measurements and coverage](results/supplement.log)

The star itself varies. With the transits masked, Lomb–Scargle peaks occur near **24.60 days** in hourly SAP, **24.64 days** in ASAS-SN g, and **24.48 days** in Gaia G. A roughly 12.34-day harmonic dominates PDCSAP. The agreement suggests modulation consistent with stellar rotation. The candidate spans different phases of that variability, and its period is about 5.8 times the modulation period. This is a source of correlated noise, with no simple rotational explanation for the narrow recurrent dips. [Activity analysis](results/activity.log)

### How much does searching change the evidence?

**At the supplied times**, the corrected depth divided by the empirical error is 7.46. With one random off-event box per retained sector and the same sector weights, none of 200,000 resampled stacks equaled the corrected depth. For SAP, nine did. These draws recycle overlapping controls. They assess a specified prediction only.

**When searching freely**, a simple [box least squares search](results/period.log) on median-filtered data favored 231.14 days for corrected flux and 346.64 days for QLP. Sparse coverage and large outliers can dominate this statistic. I therefore also searched the local box depths, requiring repeated coverage. In the [single-reduction search](results/search.log) over 5–350 days, the corrected series’ top peak at 137.090 days scored 7.24, just above the 142.796-day peak at 7.19. At that 137-day ephemeris SAP and QLP scored only 2.79 and 1.91. The individual SAP and QLP maxima were at 186.76 and 263.34 days. The 142.79-day region was distinctive for its consistency across reductions.

For a joint test I averaged the three clipped standardized losses at each usable trial time, then summed over cycles and divided by the square root of the number of contributing events. This score has no assumed Gaussian significance. I required at least five events with coverage in all three series. Where only QLP exists, in 9, 97 and 98, it fills all three slots and supplies the full score for that sector. The 80,276 logarithmically spaced trial periods ran from 30 to 350 days, with a one-hour epoch grid and the supplied 7.24-hour duration. **The highest score, 6.125, occurred at 142.78574 days**, with six events in 1, 27, 32, 38, 69 and 96. Sector 90 misses a flank coverage cut at that solution. All six contributing windows dim in all three reductions. The next distinct peak scored 5.61 at 186.76 days. [Scores by window](results/supplement.log)

![Search over period and phase, and the randomized search maxima](results/search.png)

I then shifted the sequence of valid scores cyclically by a random number of samples within each sector, preserving the observing windows and correlations among the reductions. In **35 of 635 searches (5.5%)** a peak anywhere reached the observed maximum. Removing scores within 0.6 day of each predicted center from the pool before shifting gave **16 of 635 (2.5%)**. These two runs bracket different treatments of the candidate in the controls. Gap edges, nonstationary noise, the chosen duration, inspection of multiple methods and the unknown original search across targets all limit interpretation. These are **diagnostics of chance alignments** under specified searches. Neither number is the probability that this candidate is false. [Search output](results/null.log) · [Randomizations](results/repeat.log)

## 4. Which star is dimming?

### Difference images

I used the target pixel files for the six short-cadence events and the TESS-SPOC full-frame pixel file for 69. For every pixel I fitted a local intercept, time slope, the two spacecraft position corrections and a flux loss in the predicted box. I fitted the bright star in the reference image using interpolated [SPOC pixel response functions](https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/), then displaced that model in common east–north coordinates through each detector's world coordinate system. This handles the changing spacecraft orientation. Different pixels and camera/CCD combinations see the same sky location.

I estimated spatial covariance from off-event difference images, standardized by pixel errors, and averaged that covariance equally with the identity matrix to stabilize its inverse. I fitted a common positive flux loss inside 3.75 pixels of the target. [Detector images](results/stamps.png) show why this matters. Raw pixel subtractions can be dominated by pointing residuals.

- At the star, the fitted loss is **388 ± 40 ppm** internally, consistent with the aperture result. The individual on-target pixel fits range from 313 to 463 ppm, including 369 ± 129 ppm for Sector 90 and 359 ± 101 ppm for Sector 96. The best location is about **+3.0″ east, +3.9″ north**, with only 3.72 units of improvement in the weighted squared residual over the star. I injected a 385 ppm target signal into 5,000 stacks of off-event difference images and repeated a position search. **11.0%** improved by at least that much over the true position. The radial offset of 5″ is on the high side (95th percentile 4.1″, 99th 5.5″). It deserves follow-up.
- This offset depends on the reduction. A shorter baseline with quadratic pointing terms gave (+2.0″,+2.1″), and sectors 32, 38, 69 and 96 alone gave (+0.1″,+1.5″). Omitting a single sector sometimes moved the optimum by more than 10″ from the star. Omitting pointing terms entirely shifted it south. **The data do not establish a real offset or a subarcsecond localization.**
- At the approximate positions of the 12″, 38″ and 43″ neighbors the fit worsens by about 33, 80 and 91 units relative to the optimum. The empirical covariance and pointing sensitivity preclude converting those differences into exact exclusion probabilities. None of these stars is favored. [Position fits](results/position.log) · [Injection and omission tests](results/inject.log)

![TESS difference image localization compared with injected signals](results/localization.png)

### Flux budget and independent imaging

The target's SPOC CROWDSAP ranges from 0.9951 to 0.9988 in the retained events. This still leaves enough contaminating light to matter. A total eclipse producing 385 ppm needs a flux ratio of at least about 0.000385 if both stars have the same aperture throughput, or ΔT ≲ 8.54 mag. A 50% eclipse requires twice as much light. I projected the TIC stars through the camera-specific response functions and summed over each pipeline aperture. The maxima below assume disappearance of **all** the contaminant's light and use catalog colors and magnitudes.

| Other TIC | Approx. separation | T mag | Maximum lost light in different apertures, ppm | Implication |
|---|---:|---:|---:|---|
| 684944494 | 12″ | 19.840 | 193–204 | Too faint even in total eclipse |
| 38515253 | 38″ | 17.642 | 546–953 | Enough light, poor spatial fit |
| 38515254 | 43–44″ | 17.198 | 709–1,339 | Enough light, poor spatial fit |
| 684944496 | 45″ | 19.542 | 62–188 | Too faint |
| 38515259 | 58″ | 18.411 | 68–304 | Nominally insufficient and strongly aperture-dependent |
| 38515252 | 66″ | 15.732 | 249–869 | Would lie well off the target and vary strongly with aperture |

[All modeled neighbors](results/dilution.csv) · [Gaia DR4 field](data/g4_field4) · [TIC field](data/tic2)

I checked the [Digitized Sky Survey](https://archive.stsci.edu/dss/), [DES and Legacy Survey images](https://www.legacysurvey.org/viewer/?ra=62.615088&dec=-62.178938&layer=ls-dr10&zoom=16), [DES DR2 and Legacy DR10 catalogs](https://datalab.noirlab.edu/), [SkyMapper DR4](https://skymapper.anu.edu.au/), [2MASS and WISE](https://irsa.ipac.caltech.edu/). Gaia DR4 has no second cataloged source inside 12″. Legacy DR10 lists very faint detections starting at 9.5″, with low or negative fluxes in several bands. DES resolves the 12″ neighbor. Neither catalog supplies a plausible bright source at the small northeast offset. The target saturates the central pixels in the deep optical images. Its motion from 1983 to 2025 was only about 2.6″, insufficient to uncover a coincident background star on the old plate.

![Old plates and modern ground-based images](results/fields.png)

Gaia DR4 also has no entry around this target in the [SEAPipe environment catalog](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_seapipe/sec_sea_summary/), including a query by parent identifier. The 110 epoch astrometry records have no multipeak or blended flags. The [Gaia residual image](results/gaia.png) contains structured positive and negative streaks. I cannot identify a secure companion in them or infer a calibrated contrast limit. The [DR4 image product](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_seadiffuse/sec_diffuse_summary/) is itself selected for apparently isolated point sources.

For scale, 725 Gaia DR4 sources brighter than G = 20 in a 0.25° radius imply about 0.022 such stars per random 5″ circle at uniform density. This illustrative surface density neither accounts for incompleteness near the bright star nor includes bound companions, colors or eclipse probabilities. A closer unresolved system remains possible.

## 5. Independent dynamical evidence

I used [Gaia DR4](https://arxiv.org/abs/2612.06191), including the December 2026 epoch products, and [GALAH DR4](https://www.galah-survey.org/dr4/) spectra cataloged under TESS-HERMES at [Data Central](https://datacentral.org.au/). Gaia DR2 and DR3 overlap DR4, so I did not combine their published velocities as independent epochs.

### Astrometry

The DR4 renormalized unit weight error (RUWE) is 0.946, excess noise zero and non-single-star flag zero. DR3 has RUWE 0.890. More directly, I retrieved [epoch astrometry](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) and fitted all **550 along-scan measurements in 63 visits** used by the Gaia solution. The base model projects two positions, two proper motions, parallax and a color term into scan coordinates. It recovers the catalog parallax to 0.00001 mas, with residual RMS 0.092 mas and χ² 652.36 for 544 degrees of freedom.

A circular edge-on orbit crosses the sky-plane origin at conjunction. I added two coefficients for a sine at the transit phase projected onto east and north, allowing any node. At P they are **+0.3 ± 7.1 and +1.5 ± 6.3 microarcseconds** (formal). The χ² improvement is 0.063. At twice P it is 0.050. Even allowing independent cosine coefficients improves χ² by only 0.27 and 0.78, respectively, for four extra parameters.

For a scale estimate I used the norm of the two fitted coefficients plus the largest radius of their 95% two-parameter error ellipse, scaling the covariance by reduced χ². This gives about **21 microarcseconds at P**, roughly **1.8 Jupiter masses** for a dark companion to a 0.66 solar-mass star in that circular transiting geometry. At 2P the equivalent scale is about 1.1 Jupiter masses. These are conditional bounds on **photocenter motion**. Correlated errors, eccentric orbits, luminous companions with canceling photocenter shifts, and eclipses of other stars limit their use. An Earth mass at P would produce only 0.035 microarcsecond. [Astrometry](results/astrometry.csv) · [Calculations](results/synthesis.log)

### Radial velocity

The [49 valid Gaia DR4 velocities](https://arxiv.org/abs/2612.04042) span 1,964 days. I retrieved the epochs via [Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/star/93170566) and verified the counts and velocity range against ESA. A constant gives −22.146 ± 0.180 km/s with χ² = 42.96 for 48 degrees of freedom. Gaia reports no double-lined fraction. Five [GALAH spectra](data/galah_by_id.csv) from 2016, 2017 and 2023 span −22.79 to −22.18 km/s, each with one cross-correlation peak. A constant gives −22.455 ± 0.087 km/s and χ² = 7.10 for four degrees of freedom. The visits cluster into three seasons.

I fitted separate instrument zero points plus a signed velocity coefficient multiplying −sin(2π(t−T₀)/P). Positive K is the expected circular-orbit sign for a primary transit.

| Fixed-phase fit | K at P (km/s) | K at 2P (km/s) |
|---|---:|---:|
| Gaia alone | +0.484 ± 0.231 | +0.212 ± 0.253 |
| GALAH alone | −0.077 ± 0.090 | +0.310 ± 0.123 |
| Joint | −0.003 ± 0.084 | +0.292 ± 0.111 |

The suggestive Gaia-only value at P fails the joint check. The 2P value merits disclosure. Taken literally it would require about seven Jupiter masses in a circular orbit, inconsistent with the astrometry for a dark companion. A 0.2 km/s additional GALAH scatter reduces it to 0.278 ± 0.144 km/s. The individual GALAH fits carry [quality flags](https://www.galah-survey.org/dr4/flags/) 8192 or 8208 for model extrapolation and, in one case, high spectral χ². The combined stellar fit has flag zero. These velocities cannot measure an Earth analogue's approximately 0.16 m/s signal per Earth mass here.

Four spectra also have a value near +167 km/s in [sb2_rv_50](https://www.galah-survey.org/dr4/table_schema/), a residual-fit diagnostic. They have no fitted second velocity. Each residual value is exactly 190 km/s above the primary to rounding. Among 5,524 GALAH dwarfs at 4,000–4,400 K, 1,836 have a reported residual velocity and 303 show the same offset within 0.5 km/s. I treat this as a recurring fit feature, insufficient to establish a second spectrum. [GALAH comparison](data/galah_compare) · [Velocities and phases](results/rv.csv) · [Fit statistics](results/external.log)

![Radial velocities and astrometric residuals phased at 142.790738 days](results/dynamics.png)

## 6. Could another telescope see the transit?

I propagated the original ephemeris back through the available photometry. **No usable independent transit confirmation emerged.** Several surveys can still constrain variability, the stellar properties or the surrounding scene.

| Public observations | Coverage of the supplied boxes and sensitivity |
|---|---|
| [ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/star/93170566), AV3_041027.61−621044.3 | 7,479 aperture measurements. Eight are in the boxes, of which five have quality zero, on two nights. They give −4.9 ± 3.5 parts per thousand relative to a local same-camera, same-band median. Eight clean subtraction measurements on three nights give +1.2 ± 2.5 parts per thousand. These are overlapping data. Individual errors are about 7–9 parts per thousand. The proposed signal is just **0.39** parts per thousand. |
| [Gaia DR4 epoch photometry](data/gaia_lc.json) | 103 records, 87 unflagged G measurements. Closest G measurement is 1.46 days from a predicted midpoint. BP and RP also miss. |
| [AllWISE](https://irsa.ipac.caltech.edu/wise/) and [NEOWISE](https://irsa.ipac.caltech.edu/Missions/wise.html) via IRSA | 92 multiepoch and 818 reactivation records within 3.6″. Nearest samples are 31.72 and 2.09 days away, respectively. |
| [SkyMapper](https://skymapper.anu.edu.au/) object 497733755 | 43 photometry records. The nearest image date/time is about 2.22 days from the prediction. |
| [NASA time-series archive](https://exoplanetarchive.ipac.caltech.edu/) | SuperWASP J041027.51−621044.8 has a single listed point. No matching KELT time series. |

For ASAS-SN I used BJD_TDB, comparison points 1–60 days away, and a representative 37 mJy g-band baseline for the subtraction data. Multiple exposures per night share systematics, making the formal errors optimistic. For the infrared and SkyMapper coverage checks approximate dates suffice because the misses are measured in days. Ephemeris extrapolation into older data is uncertain. These tests could miss a shallow event. [Aperture comparisons](results/asas_reduced.csv) · [Subtraction comparisons](results/asas_subtracted.csv)

I also checked the ESO ObsCore pointing centers within 18″, the Gaia–RAVE crossmatch and public spectroscopic catalog coverage. I found no precision velocity series for a dynamical confirmation. Some direct SIMBAD, broad MAST cone and CHEOPS TAP requests timed out. I used target-specific MAST, VizieR, ESA, Data Central and NOIRLab queries where possible. I could not verify a complete CHEOPS or private follow-up inventory. I did not infer a negative measurement from a failed query.

## 7. Size, orbital distance and the habitable-zone claim

The host is consistent with a nearby late-K dwarf. I adopted the [TIC parameters archived at ExoFOP](data/exofop) as a transparent working scale, with independent checks.

| Source | What it contributes |
|---|---|
| TIC v8.2 | 4,203 ± 171 K, 0.626 ± 0.081 solar radii, 0.660 ± 0.083 solar masses, 0.110 ± 0.010 solar luminosities |
| [GALAH DR4 combined spectrum](data/galah_dr4.mainstartable) | 4,202 ± 67 K, log g = 4.63 ± 0.11, estimated mass 0.552 solar masses and E(B−V) = 0.035. That mass and gravity imply about 0.60 solar radii. |
| [StarHorse 2021](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/354&-c=62.615055%20-62.178958&-c.rs=4) | About 4,341 K, log g = 4.70 and 0.60 solar masses. The parameters are model dependent. |
| [Gaia DR4 RVS](data/g4_ap_rvs) and [XP](data/g4_ap_xp) | Calibrated spectroscopy gives about 4,094 K. One XP solution instead gives 6,005 K, G extinction 2.53 mag and a high derived luminosity. I reject that hot, highly reddened solution for this calculation. It conflicts with the spectra and the [IRSA full sightline dust estimate](data/dust) of E(B−V) ≈ 0.026–0.030 mag. |

At 59.6 pc the 2MASS Kₛ magnitude 8.764 gives absolute Kₛ about 4.89. The optical and infrared brightness, low reddening and gravities support the dwarf interpretation. The adopted mass and radius give a central circular transit of about **6.96 hours** including the planet radius. The specified 7.24 hours is reasonable. The fitted duration is somewhat longer, especially for a noncentral chord. Stellar-radius uncertainty, baseline errors and a slower transit near apastron could account for this. There is no precise eccentricity measurement.

Assuming all the light loss occurs on the target, I used the fitted radius ratio times stellar radius, Kepler's third law with negligible companion mass, and luminosity divided by squared orbital distance in AU. Drawing independent Gaussian stellar quantities from the TIC errors gives indicative intervals. Stellar systematics and covariance are additional uncertainties.

| Conditional inference | Median | Approximate 16th–84th percentile interval |
|---|---:|---:|
| Planet radius | 1.36 Earth radii | 1.15–1.57 |
| Semimajor axis | 0.465 AU | 0.446–0.484 |
| Irradiance at semimajor axis | 0.510 Earth flux | 0.451–0.577 |

At 4,203 K the one-Earth-mass runaway-greenhouse and maximum-greenhouse polynomial limits of [Kopparapu et al. (2014)](https://doi.org/10.1088/2041-8205/787/2/L29) are approximately 0.96 and 0.27 Earth flux. The nominal irradiance falls between them. Eccentricity affects the range of fluxes. Neither the atmosphere, water inventory, mass, density nor surface conditions are known. A different host would change all three inferences.

## 8. Final judgment and decisive follow-up

**The leading explanation is a small planet transiting TIC 38515255 every 142.79 days. The correct current status is an unvalidated candidate.** Repetition across observing seasons, stable depth under multiple reductions, the spatial test and Gaia's dynamical limits are the strongest evidence. A single bad sector, a simple period alias, the nearest cataloged star and a normal stellar eclipsing companion to the target all fit the evidence poorly. The most credible remaining alternatives are a faint unresolved eclipsing system and a chance alignment of variability or instrumental residuals. A numerical false-positive probability would require a calibrated discovery selection function, binary and planet population assumptions, and better constraints on very close companions.

The most informative next observation is a **predicted transit with an independent, high-precision instrument**, with sufficient spatial resolution or simultaneous neighbor monitoring and an out-of-transit baseline. Aim for sensitivity well below 400 ppm over the event. A second color would help test dilution. High-resolution imaging with a measured contrast curve to roughly 8–9 magnitudes where feasible would address blends. A single nondetection only becomes decisive if both precision and timing coverage are adequate.

- The next supplied midpoint, cycle +5, is **BJD_TDB 2461482.77129**, 18 March 2027 about 06:31 on the barycentric TDB calendar. My corrected-flux fit predicts **2461482.7372**, about 05:42, with a formal 95% midpoint range of 04:10–07:43. The SAP fit centers near 06:22.
- A planning window should cover at least **BJD_TDB 2461482.51–2461483.01**, plus baseline on each side and margin for timing systematics. These are barycentric times. Convert to observatory UTC and check visibility before scheduling. This is a prediction, with no assertion of scheduled observations.

### Reproducibility and credits

The accompanying [analysis guide](REPRODUCE.md) identifies the inputs, scripts, survey queries, fits and diagnostic files. All calculations and figures are original to this audit. Public TESS data were obtained from NASA and STScI/MAST, including SPOC, TESS-SPOC, MIT QLP and other credited high-level science products. This work used ESA Gaia data processed by DPAC, including [Gaia Collaboration, Prusti et al. (2016)](https://doi.org/10.1051/0004-6361/201629272), [Gaia DR4](https://arxiv.org/abs/2612.06191) and the [epoch astrometry documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_epoch_data/ssec_cu3ast_epoch_astrom.html). Other sources include ASAS-SN, GALAH/TESS-HERMES, the NASA Exoplanet Archive and ExoFOP at IPAC, CDS/VizieR, IRSA, the Digitized Sky Survey, SkyMapper, DES and the DESI Legacy Imaging Surveys. The reported interpretation is my own.
