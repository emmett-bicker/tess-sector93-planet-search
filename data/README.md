# Data

Nothing here is secret or special: every observation is public and comes from NASA's TESS mission.

## Stored in this folder

- `lightcurves/<TIC>.npz`: brightness over time for 62 stars, averaged into 10-minute steps. They cover every star with a
  new candidate, TIC 38515255 and 29778547, some others, and five stars with known planets. Arrays: `time` (BTJD, days),
  `flux` (1 = normal brightness), `sector`. Made by `code/fetch_lightcurves.py`.
- `known_planets.jsonl`: five known planets, to test the checker.
- `other_listings.csv`: signals that a web search found on other people's pages, with links.
- `agent_doubts.csv`: for the new candidates and the strongest unclear signals, what the agent that found the signal wrote
  about its weak points, in short words. The full notes are in `results/swarm/BEST_PLANETS_final.jsonl`, field `notes`.

## Fetched by a script

| What | How | Source |
|---|---|---|
| Light curve of any other star | `python code/fetch_lightcurves.py <TIC>` (1 to 2 s per star) | [QLP at NASA's MAST archive](https://archive.stsci.edu/hlsp/qlp), [doi:10.17909/t9-r086-e880](https://doi.org/10.17909/t9-r086-e880) |
| NASA and ExoFOP planet lists, RAVEN, Lastovka et al., Claybrook, eumemic | `python code/crossmatch_catalogs.py --download` (about 60 MB, into `data/catalogs/`) | [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu), [ExoFOP](https://exofop.ipac.caltech.edu/tess/), [RAVEN](https://doi.org/10.5281/zenodo.19661443), [Lastovka et al.](https://doi.org/10.5281/zenodo.23504163), [Claybrook](https://doi.org/10.5281/zenodo.25648885), [eumemic/exoplanets](https://github.com/eumemic/exoplanets) |
| Known variable stars and older searches | `python code/check_variable_stars.py` | [VizieR](https://vizier.cfa.harvard.edu) |

## Fetched by hand

**T16 candidates** (Roth et al. 2026): Harvard's archive did not answer scripts on 26 December 2026. Open
[doi:10.7910/DVN/CWEUGW](https://doi.org/10.7910/DVN/CWEUGW), download the candidate table with 11,143 rows (it has the
columns `TICID`, `ra`, `dec`, `P_med`) and save it as `data/catalogs/t16_candidates.csv`.

## The full Sector 93 data set (378 GB, only for a new search)

The original scripts expect a Modal volume named `tess-sector93-qlp-v2`:

- Star list: `https://archive.stsci.edu/hlsps/qlp/target_lists/s0093.csv` (2,185,816 stars).
- One file per star: `https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp/s0093/AAAA/BBBB/CCCC/DDDD/hlsp_qlp_tess_ffi_s0093-AAAABBBBCCCCDDDD_tess_v01_llc.fits`,
  where `AAAABBBBCCCCDDDD` is the star number filled with zeros to 16 digits.
- `shards/shard_000_lc.parquet` to `shard_218_lc.parquet`, 10,000 stars each, one row per measurement: `tic_id, time,
  sap_flux, kspsap_flux, det_flux, kspsap_flux_sml, kspsap_flux_lag, sap_bkg, quality`.
- `catalog.parquet`, one row per star: `tic_id, tessmag, ra, dec, radius, mass, teff, logg, mh, camera, ccd, crowdsap,
  n_cadences, n_good`.
