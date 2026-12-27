# Context: planet search in TESS Sector 93

This file is all you need to continue the project without the old chats. State: 26 December 2026.

## 1. The result, bad news first

**No planet has been discovered or confirmed.** The project found 429 repeating dips in the light of 385 stars.
Each dip could be a planet, but also a pair of stars, a neighbouring star or noise.

| Label | Signals | Meaning |
|---|---:|---|
| `new_candidate` | 13 | Passed the tests, is on no list that was checked, and a second measurement agrees: 11 at the same period, 2 at a simple fraction of it. Each one still has an open doubt, see section 2. |
| `new_weaker` | 24 | Passed the tests, is on no list that was checked, but the second measurement is weaker. |
| `disputed` | 1 | TIC 38515255, the Earth-sized favourite. See section 3. |
| `partly_checked` | 28 | Passed the light tests. Its position on the pixel images was never measured. |
| `unclear` | 81 | A test raised a doubt that nobody resolved. 34 of them were rejected only by a pixel test that turned out to be unreliable, see section 4. |
| `not_checked` | 149 | Found in the second run and never vetted. |
| `already_listed` | 50 | The same signal is in someone else's public list, as a candidate or as an unvetted detection. |
| `false_alarm` | 83 | Failed a test, or is published as a false positive. |

Every signal is in [findings/candidates.csv](findings/candidates.csv) with its star, period, depth, size, strength,
label, reason and source file. Section 9 lists them all.

What was said in the chats, and what holds now:

| Said in the chat | What holds on 26 December 2026 |
|---|---|
| 22 "ironclad worlds" | They passed that session's tests. None is confirmed. The second measurement agrees with 8 of the 22, and 4 of the 22 are in other people's public lists too. |
| No candidate is in any public list | 50 are, some only as unvetted detections. 4 more are called false positives there. The session did not look at T16, Lastovka et al. and skydex.org, and new lists came out after it. |
| TIC 394564171 is new and ready to submit | It is in the T16 list from April 2026, at the same period. |
| TIC 38515255 may be a second Earth | Disputed and weak. See section 3. |

## 2. The new candidates

"S/N" is the strength of the dip compared with the noise. "S/N second" comes from `code/check_candidate.py`, which is
simpler than the original tests and so gives lower numbers. "Expected" is what that script measures when a dip of the
listed depth is planted in the same star. "Blind search" says which period the script finds when it is not told one.
Sizes assume that the light is lost at this star and that the star is single.

**None of them is free of doubt.** The last column says in short words what the agent that found the signal wrote about
its weak points, and which test raised a doubt. Most doubts are of the same kind: the dip may come from a star so close by
that TESS cannot separate it, or from two stars that eclipse each other.

### 4 that passed every test of the session

| TIC | Period (d) | Size (Earth = 1) | Light (Earth = 1) | Distance (ly) | S/N listed | S/N second (expected) | Blind search | Known doubt |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 271725587 | 20.7609 | 6.3 | 52.1 | 1,665 | 24.1 | 19.9 (24.1) | same period | a grazing pair of stars or an unresolved blend is still possible |
| 269849102 | 3.3603 | 5.9 | 46.2 | 854 | 30.3 | 13.2 (16.8) | same period | the companion may be a small star or a brown dwarf; the dip is grazing, so its size is poorly known |
| 426792772 | 13.0529 | 7.0 | 143.1 | 1,096 | 11.6 | 9.8 (13.0) | same period | a blend is not excluded: a brighter star lies 14.9 arcsec away, less than one TESS pixel |
| 141822624 | 7.4789 | 2.4 | 182.2 | 1,546 | 12.9 | 9.4 (10.3) | same period | a blend is not fully ruled out; a star 4.8 arcsec away is about five magnitudes fainter |

### 9 where a test of the session raised a doubt

| TIC | Period (d) | Size (Earth = 1) | Light (Earth = 1) | Distance (ly) | S/N listed | S/N second (expected) | Blind search | Known doubt |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 343723608 | 4.9461 | 15.7 | 1,461 | 4,305 | 42.0 | 17.6 (16.9) | same period | star may be a binary (too bright for its colour); the companion may be a brown dwarf or a small star |
| 276737768 | 19.3607 | 10.4 | 283.6 | 2,594 | 14.3 | 12.9 (17.3) | 1/8 of the period | star may be a binary (too bright for its colour); a brown dwarf, a small star or an unresolved blend is still possible; strongly grazing |
| 382480103 | 11.1750 | 14.0 | 329.4 | 2,329 | 32.4 | 10.0 (11.8) | same period | star may be a binary (too bright for its colour); crowded field: only 37 to 43% of the light is this star's; the dip lasts longer than a circular orbit allows |
| 393198038 | 4.0091 | 12.8 | 941.9 | 4,052 | 16.1 | 9.7 (6.9) | same period | star may be a binary (too bright for its colour); variable star with strong noise; an unresolved eclipsing pair of stars is still possible |
| 402751494 | 10.3595 | 8.6 | 650.8 | 2,552 | 35.6 | 8.6 (16.1) | same period | star may be a binary (too bright for its colour); odd and even dips differ by 4 sigma in the small aperture, not in the others; blend checks needed |
| 158099580 | 21.6012 | 3.0 | 23.5 | 375 | 12.5 | 8.4 (9.5) | 1/2 of the period | a neighbouring star sits where the light is lost; a faint star 1.9 arcsec away cannot be told apart; a background pair of stars is possible; only four dips |
| 287495462 | 25.8713 | 5.0 | 144.5 | 2,608 | 15.6 | 8.3 (13.2) | same period | star may be a binary (too bright for its colour); position uncertain: the light loss peaks about 3 arcsec from the star, and the result shifts with the method |
| 361973079 | 12.9395 | 3.3 | 86.3 | 638 | 7.8 | 8.1 (6.9) | same period | a neighbouring star sits where the light is lost; crowded field; several neighbours could produce the dip |
| 446877790 | 2.4438 | 9.6 | 59.6 | 1,148 | 38.2 | 8.1 (15.2) | same period | star may be a binary (too bright for its colour); the agent calls it high-risk: a brown dwarf, a close pair of stars or a grazing eclipse is still possible |

### 10 more that passed, but that others found too

These passed the session's tests and agree in the second measurement, so the dips are probably real. They are not new.
"eumemic" looks at a single image for the position. For TIC 278182105 the session added up images of 16 sectors, and they
put the light loss on the star itself. For TIC 30400822 its images were too weak to tell.

| TIC | Period (d) | Size (Earth = 1) | S/N second (expected) | Where it is listed, and known doubts |
|---|---:|---:|---:|---|
| 343485889 | 5.6420 | 14.2 | 30.0 (31.9) | in T16 search (Roth+ 2026) at 5.6420 d (this star); also the star is brighter than a single star of its colour: possible binary; Gaia sees the star wobble: possible binary |
| 325018789 | 5.0551 | 6.3 | 16.2 (23.5) | in skydex.org at 5.0551 d (this star, published 17 December 2026 by dhillonv10; first listed by Tim Lantin) |
| 278182105 | 4.1928 | 5.7 | 12.8 (11.3) | in eumemic vetted detections at 4.1928 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 345170553 | 7.2726 | 5.8 | 12.7 (20.3) | in T16 search (Roth+ 2026) at 7.2697 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 121449686 | 9.6146 | 11.0 | 11.6 (15.9) | in T16 search (Roth+ 2026) at 9.6127 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 260505562 | 21.4143 | 2.6 | 9.3 (9.2) | in Claybrook 2026 at 21.4144 d (this star, Tier 1) |
| 30400822 | 10.8737 | 2.2 | 8.6 (8.8) | in eumemic vetted detections at 10.8737 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 31943185 | 1.2008 | 1.2 | 7.7 (6.0) | in Nguyen 2026 graded detections at 1.2008 d (this star, but not one of its candidates); doubt noted by the agent that found it: nearby stars and leftover noise are possible explanations; much weaker in Sector 93 alone |
| 216780294 | 3.7891 | 10.1 | 7.7 (15.3) | in T16 search (Roth+ 2026) at 3.7893 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 358401803 | 16.9380 | 2.6 | 7.3 (7.8) | in Claybrook 2026 at 16.9380 d (this star, Tier 1) |

### 24 that the second measurement supports less

Weaker than S/N 7 there, or another period came out stronger. Six of them are outshone by another listed signal of the
same star, which counts less against them.

| TIC | Period (d) | Size (Earth = 1) | Light (Earth = 1) | Distance (ly) | S/N listed | S/N second (expected) | Blind search | Known doubt |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 287425682 | 37.5074 | 6.0 | 27.8 | 2,118 | 25.9 | 9.7 (16.8) | other period stronger (45.3115 d) | unresolved eclipsing pairs of stars or brown dwarfs are still possible; the true period may be twice as long |
| 389011781 | 10.3871 | 5.8 | 317.7 | 1,874 | 18.6 | 8.9 (14.2) | other period stronger (4.5880 d) | star may be a binary (too bright for its colour); the dip gets shallower in later sectors; a star 3.5 arcsec away is 5.6 magnitudes fainter |
| 238078013 | 13.3123 | 2.5 | 40.4 | 655 | 11.6 | 8.8 (11.5) | finds its other signal (5.782 d) | the light loss peaks about 5 arcsec from the star; blends need checking |
| 141822624 | 50.5842 | 3.7 | 14.2 | 1,546 | 15.5 | 8.6 (13.3) | finds its other signal (7.479 d) | the light loss peaks about 4 arcsec from the star; the depth depends on the aperture; a blend is possible |
| 287425682 | 139.9479 | 7.9 | 4.80 | 2,118 | 20.4 | 8.6 (18.3) | other period stronger (67.9660 d) | unresolved eclipsing pairs of stars or brown dwarfs are still possible; only three clean dips |
| 292298253 | 41.3258 | 2.9 | 3.04 | 311 | 12.4 | 7.8 (8.9) | other period stronger (2.3857 d) | a star 10.1 arcsec away could cause the dip; no dip was observed in Sector 93 |
| 382246532 | 4.7576 | 1.4 | 162.5 | 614 | 8.8 | 7.1 (7.0) | other period stronger (6.9741 d) | tentative: a faint star 7.9 arcsec away could cause the dip, and Sector 93 gives no support |
| 350861890 | 9.0952 | 1.3 | 68.5 | 646 | 9.7 | 7.0 (10.8) | finds its other signal (16.570 d) | depth and position depend on the method; unresolved blends are possible |
| 118147695 | 44.1427 | 4.8 | 8.92 | 988 | 12.6 | 6.8 (5.8) | other period stronger (24.3549 d) | a diluted eclipse of another star is possible; faint sources lie 1.6 and 2.3 arcsec away |
| 238873381 | 0.9903 | 1.8 | 1,038 | 742 | 9.0 | 6.8 (5.4) | other period stronger (9.3034 d) | active star; the depth may depend on the aperture; weak in Sector 93 alone |
| 348992015 | 20.9412 | 3.1 | 10.3 | 866 | 10.8 | 6.6 (7.5) | other period stronger (31.4886 d) | a star 7.3 arcsec away could mimic the dip |
| 365080867 | 5.5589 | 5.0 | 11.3 | 221 | 12.8 | 6.5 (4.4) | other period stronger (12.0593 d) | star may be a binary (too bright for its colour); crowded field; the depth depends on the aperture; stellar activity needs testing |
| 238894198 | 8.7143 | 3.0 | 39.4 | 843 | 8.2 | 6.4 (8.3) | finds its other signal (5.563 d) | timing and depth vary slightly with the aperture and the background removal |
| 369963576 | 3.6920 | 4.0 | 360.6 | 1,568 | 10.2 | 6.3 (7.1) | other period stronger (6.5884 d) | stellar activity and blends are not ruled out |
| 220423277 | 36.1933 | 2.2 | 21.9 | 737 | 12.6 | 6.3 (8.2) | other period stronger (25.3468 d) | the light loss peaks 8.6 arcsec from the star in one analysis, within 2 arcsec in another; later dips are shallower |
| 362125656 | 18.4259 | 8.0 | 160.8 | 2,484 | 12.5 | 6.2 (5.3) | other period stronger (33.3551 d) | star may be a binary (too bright for its colour); probably a wide pair of stars, 4 arcsec apart; which of the two dims is unclear |
| 238028372 | 9.5211 | 1.9 | 122.9 | 777 | 10.6 | 6.2 (7.8) | other period stronger (7.1881 d) | 81 of 4,095 shuffles did as well; a faint star 6.3 arcsec away could be enough to cause the dip |
| 30400822 | 37.5049 | 2.4 | 11.7 | 873 | 13.0 | 6.0 (11.1) | other period stronger (5.2834 d) | the images fit a faint neighbour slightly better than this star |
| 325393568 | 16.1687 | 2.1 | 55.9 | 426 | 9.0 | 5.9 (6.3) | other period stronger (13.2915 d) | the position is unstable between sectors; odd and even dips differ by 2.5 to 3.1 sigma in some analyses |
| 238078013 | 1.7465 | 1.4 | 605.7 | 655 | 7.2 | 5.8 (6.0) | finds its other signal (5.782 d) | tentative third signal, weak in Sector 93 alone; more dips are needed |
| 339732815 | 37.1852 | 2.1 | 1.66 | 428 | 7.0 | 5.4 (5.5) | other period stronger (71.1248 d) | the pixels do not show which star dims; the size varies from 1.8 to 2.6 Earths with the method |
| 366055101 | 12.8453 | 9.6 | 132.5 | 2,414 | 14.0 | 5.1 (5.9) | other period stronger (20.6350 d) | star may be a binary (too bright for its colour); the mass of the companion is unknown, so it may not be a planet |
| 317129023 | 0.5177 | 4.1 | 11,008 | 1,838 | 10.1 | 4.7 (3.2) | same period | star may be a binary (too bright for its colour); may be a blend, a pulsation or a pair of stars at twice the period; the agent calls it lower priority |
| 141822624 | 22.9546 | 2.2 | 40.8 | 1,546 | 8.7 | 4.5 (9.6) | finds its other signal (7.479 d) | the light loss peaks about 8 arcsec from the star; a background source is possible |

## 3. TIC 38515255, the favourite

A star 194 light-years away. The dip repeats every 142.79 days, lasts about 7.3 hours and takes away about 0.04% of the
light. If it is a planet, it is about 1.36 times as wide as Earth and gets half of Earth's light. It is already public
as an unvalidated candidate: [working paper](https://doi.org/10.5281/zenodo.25361576),
[page](https://skydex.org/tic-38515255-transit-candidate).

For it:
- Nine of the expected times were observed between 2018 and 2025. Added up, they show a dip in several data products
  made by NASA and MIT.
- Two AI audits that did not see the earlier work kept it.
  [One](results/tic38515255/audit_astra.md): "credible planet candidate, unvalidated", and "would not announce a discovery".
  [The other](results/tic38515255/audit_neon.md): "likely real", awaiting confirmation. A third audit ended without a verdict.
- Gaia's measurements rule out a heavy companion on that orbit.

Against it:
- The second measurement gives only S/N 5.5 (8.3 expected). Three of 1,000 random clocks do as well.
- The blind search prefers 198.6 days.
- One audit found that 2.5% to 5.5% of shuffled searches give something as strong.
- The automatic pixel test put the light loss next to the star. A later, finer pixel analysis put it on the star and
  explained the first result as a measurement error. In `results/vetting/courtroom_master_verdicts.json` it still
  stands as "quarantined"; that verdict is written into `code/original/build_courtroom_master.py` by hand.

What would test it: the next dip is due on **18 March 2027 at about 06:30 UTC**. Nothing should happen half an orbit
earlier, on 5 January 2027 at about 21:00 UTC. The dip is too shallow for most telescopes on the ground, and it was not
checked whether TESS will be looking at the star then.

## 4. How the search was done

1. **Data.** All 2,185,816 light curves of TESS Sector 93 from the MIT Quick-Look Pipeline (QLP), 378 GB, copied from
   NASA's public archive into 219 table files on a cloud volume. [data/README.md](data/README.md) says how to rebuild it.
2. **First tries, 16 December.** Three AI models each searched for an hour. Their 89 unlisted signals went through one
   sweep (`sweep_all_unlisted_s93.py`), and a few were checked by hand. See section 6.
3. **Swarm.** 16 AI agents (GPT-6.3-Astra), each with its own graphics card, worked together through a shared folder with
   a short prompt and no fixed recipe. Run 1 took 8 hours and gave 262 signals (`collab_astra_swarm.py`). Run 2 added 167
   and was stopped early (`collab_astra_swarm_wave2.py`). The swarm called its own list "follow-up targets".
4. **Vetting, 17 December.** 268 of the 429, plus TIC 394564171:
   - Round 1 (`killer_vet_all.py`): all sectors combined, odd against even dips, a second dip, the shape, Gaia, position
     on the pixels, shuffled data.
   - Round 2 (`level2_redteam.py`): slow noise, NASA's 2-minute data, combined pixel images.
   - Round 3 (`level25_bulletproof_all.py`, `level25_retry_top15.py`, `core_vs_halo_titans.py`): star type, known variables, finer pixels.
   - `build_courtroom_master.py` joins them. 48 signals passed.
5. **Second look, 26 December.** Every signal was compared again with the public lists and measured again with the new
   scripts in `code/`. This was done by another AI, with the same TESS observations. It is not an independent telescope.

Weak spots of the vetting:
- **The automatic pixel tests threw out signals that may be real.** They take the brightest spot of a small image, and in many cases
  that was noise or stray light, not the star. In round 1 the rejected spots lie as far from the star as randomly chosen
  pixels would: half of them beyond 78 arcsec, where chance gives 76. 39 swarm signals and 21 earlier ones
  were rejected by nothing else, so they never got a better image test. They are `unclear` now, unless someone else's list
  decides the label. For 30 of the 39 swarm signals the agents' own images put the light loss within 5 arcsec of the
  star. Other people have published TIC 140511927 and 89247735 as candidates. The table below this list shows the strong ones.
- The pixel test of the 16 December sweep had also rejected TIC 121449686, 216780294, 343343409 and 390719318. The swarm
  found them again, two of them passed the later rounds, and all four are in T16.
- The limits of round 1 were loosened after the results were seen. 194 rejections became 121.
- The check against known variable stars returned nothing for all 94 stars in round 3, perhaps because the server was
  down. It was repeated on 26 December: none of the 429 has a known variable star at its period within 60 arcsec.
- The pixel test gave no result for 35 signals, for 34 of them because NASA's image server timed out. They passed
  without it.

The 13 signals with S/N 7 or more that only this test rejected, on none of the lists in section 5:

| TIC | Period (d) | Size (Earth = 1) | S/N second (expected) | Blind search | Light loss, round 1 (arcsec) | Light loss, agent's images (arcsec) | Known doubt |
|---|---:|---:|---:|---|---:|---:|---|
| 29778547 | 9.2277 | 3.6 | 15.2 (15.2) | same period | 29 | 1.3 | variable star; precise velocity measurements are needed |
| 29778547 | 16.2461 | 3.5 | 13.8 (16.9) | finds its other signal (9.228 d) | 84 | – | variable star; found only after the 9.23-day dips were removed |
| 218757121 | 1.7638 | – | 23.1 (11.4) | same period | 95 | 0.4 | two almost equally bright stars 0.7 arcsec apart; a brown dwarf, an eclipsing pair of stars or a blend is still possible |
| 179578210 | 23.6458 | 4.3 | 10.1 (13.1) | other period stronger (1.1655 d) | 43 | – | a faint star 2 arcsec away could be the one that dims; the depth depends on the aperture |
| 167525987 | 76.3876 | 3.5 | 9.2 (10.7) | other period stronger (85.8256 d) | 49 | 2.0 | a grazing pair of stars, an eccentric orbit or foreign light is still possible |
| 294329587 | 45.8527 | 2.2 | 8.9 (10.6) | other period stronger (1.8879 d) | 86 | 2.1 | an eclipsing pair of stars 21 arcsec away disturbs the light; an unresolved source is possible |
| 141823630 | 5.7730 | 4.9 | 8.5 (9.8) | same period | 80 | 2.1 | the depth varies with the aperture and the year; the size of the star is uncertain |
| 25131743 | 9.7705 | 2.2 | 8.4 (7.5) | same period | 55 | 1.8 | the agent calls it low-confidence, with a serious blend risk: Gaia sees the star wobble strongly (RUWE 19.6) |
| 49297186 | 5.7786 | 8.3 | 7.6 (11.4) | same period | 49 | 0.4 to 1.1 | the size of the star and the share of foreign light are uncertain; another star lies 3.7 arcsec away |
| 177311576 | 19.9602 | 3.0 | 7.4 (10.2) | same period | 62 | 1.2 | odd and even dips differ by 2.6 sigma; a blend or a pair of stars is not excluded |
| 375032231 | 13.8797 | 2.8 | 7.3 (7.0) | other period stronger (10.7104 d) | 105 | – | a star 7.1 arcsec away cannot be excluded as the one that dims; the period is close to TESS's own orbit |
| 349090987 | 9.5615 | 3.7 | 7.2 (9.8) | same period | 73 | 2.0 | a grazing blend needs checking; the star has a second signal at 12.96 days |
| 383618351 | 19.5058 | 7.0 | 7.0 (8.5) | same period | 97 | 0.9 | unresolved pairs of stars and foreign light are still possible; only seven dips |

TIC 29778547 has a third signal at 5.3264 days (S/N 9.3), whose position was never measured. If all three are planets,
they are 2.6, 3.6 and 3.5 times as wide as Earth. But the star is variable, and that alone can fool such a search, so
rule that out first.

## 5. Which lists were compared

| List | Entries | Note |
|---|---:|---|
| NASA Exoplanet Archive, TESS objects of interest | 8,183 | fetched 26 December 2026 |
| NASA Exoplanet Archive, confirmed planets | 6,488 | fetched 26 December 2026 |
| ExoFOP, TESS objects of interest | 8,198 | fetched 26 December 2026 |
| ExoFOP, community candidates | 5,139 | fetched 26 December 2026 |
| T16 search, [Roth et al. 2026](https://arxiv.org/abs/2604.18579) | 11,143 | covers sectors 1 to 13 only |
| [RAVEN](https://zenodo.org/records/19661443) | 2,170 vetted, 14,815 unvetted | |
| Faint-star search, [Lastovka et al. 2026](https://arxiv.org/abs/2610.28518) | 1,376 | three small fields only |
| Claybrook, [version of 26 December 2026](https://doi.org/10.5281/zenodo.25648885) | 450, and 95 removed | an informal catalogue on Zenodo, first version 30 November 2026 |
| [eumemic/exoplanets](https://github.com/eumemic/exoplanets) | 2,990 graded, 13,516 vetted, 264,468 raw | an informal search of 4 million stars, public since October 2026 |
| [skydex.org](https://skydex.org) | 1,579 pages and their files | searched for every star number |
| VSX, Gaia DR3 and TESS eclipsing pairs, DTARPS, DIAMANTE, Olmschenk et al. 2021 | asked by position | through VizieR |

A match means the same star, or a neighbour within 150 arcsec, at the same period or a simple multiple of it. "New"
means only: on none of these lists on 26 December 2026. A web search on the same day looked for the star
numbers of all signals in the tables, texts and papers of 381 Zenodo records about TESS planet candidates from October to
December 2026, and for those of the new candidates in GitHub code. GitHub did not
answer for TIC 402751494, 426792772, 446877790 and 29778547. The finds, from Aggarwal, Benoit, Gilmore, Molina,
Nguyen, Patil and Rahle, are in [data/other_listings.csv](data/other_listings.csv) and count as listed here. Sixteen large
files on Zenodo were left out.

Other people publish such lists almost every week, so this check goes stale quickly. What the swarm itself compared on
17 December, including two more small lists (Molina, Planodia), is in the field `catalog_check` of its result file.

In TIC 389011781 the strongest period is 4.588 days, both in the blind search and in RAVEN,
not the listed 10.387 days.

## 6. Earlier signals and dead ends

94 signals from before the swarm are in [findings/earlier_signals.csv](findings/earlier_signals.csv): 49 false alarms,
32 already listed, 3 partly checked, 10 unclear. The ones that were once favourites:

| TIC | Period (d) | Size | Label | Why |
|---|---:|---:|---|---|
| 153549032 | 4.1418 | – | partly_checked | passed the 16 December sweep, not part of the later rounds |
| 303470259 | 2.1243 | 13.6 | partly_checked | passed the 16 December sweep, not part of the later rounds |
| 363523015 | 9.8051 | 13.8 | partly_checked | passed the 16 December sweep, not part of the later rounds |
| 31321814 | 3.6833 | 15.2 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 59556919 | 8.7141 | 16.4 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 119668313 | 7.1417 | 14.2 | unclear | second dip at phase 0.71 (3.95 sigma, 1654 ppm), light loss not steady on the star; put on hold |
| 160460956 | 10.9041 | 17.9 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 217156453 | 3.5289 | 9.8 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 309645918 | 2.1671 | 10.1 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 351174626 | 3.9545 | 12.9 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 359986331 | 3.8035 | 10.0 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 362850530 | 3.6082 | 16.2 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 403994301 | 6.3563 | 7.9 | unclear | rejected only by the pixel test of 16 December, which is unreliable (CONTEXT.md, section 4) |
| 167169658 | 8.6149 | 13.7 | already_listed | in Aggarwal 2026 at 8.6149 d (this star, published 22 November 2026 as a planet candidate); passed the 16 December sweep, not part of the later rounds |
| 271581268 | 6.1769 | 18.4 | already_listed | in T16 search (Roth+ 2026) at 6.1771 d (this star); passed the 16 December sweep, not part of the later rounds; Gaia sees the star wobble (RUWE 1.582): possible binary |
| 288228837 | 2.6584 | – | already_listed | in Patil 2026 at 2.6584 d (this star, published 9 December 2026, dropped there: false-positive estimate 45%); two sectors only (57 and 84); grazing, so the size is unknown; false-positive estimate 0.07 on average over 11 runs (0.01 to 0.21) |
| 303845679 | 5.3898 | 13.1 | already_listed | in T16 search (Roth+ 2026) at 5.3899 d (this star); 10 of 13 expected dips seen, one position measurement too noisy; never followed up |
| 363935483 | 4.4370 | 19.7 | already_listed | in T16 search (Roth+ 2026) at 4.4368 d (this star); passed the 16 December sweep, not part of the later rounds |
| 394564171 | 4.9816 | 16.0 | already_listed | in T16 search (Roth+ 2026) at 4.9816 d (this star); Gaia RUWE 1.49 and a weak second dip half an orbit later: possible binary; was the first submission candidate |
| 418188666 | 5.8689 | 19.5 | already_listed | in T16 search (Roth+ 2026) at 5.8721 d (this star); passed the 16 December sweep, not part of the later rounds |
| 418352272 | 3.5979 | 11.1 | already_listed | in RAVEN unvetted peaks at 3.5980 d (this star); passed the 16 December sweep, not part of the later rounds |
| 294154428 | 161.6100 | 11.7 | false_alarm | odd dips 4400 ppm, even dips 7900 ppm: eclipsing pair of stars with twice the period, 323.21 d |

Other dead ends:
- **Temperate worlds of the swarm.** Its summary names eight signals that could have mild temperatures. One is
  TIC 38515255. The other seven were never vetted and are weak in the second measurement, S/N 0.8 to 5.4: 38461521 (93.0 d, S/N 5.4); 76172906 (57.5 d, S/N 4.2); 389672553 (58.7 d, S/N 2.5); 142081623 (36.5 d, S/N 2.2); 349646780 (24.3 d, S/N 1.6); 370040026 (143.3 d, S/N 1.5); 280866656 (20.4 d, S/N 0.8).
- **Swarm with fixed rules.** A first version with a checklist and limits was stopped because it was too prescriptive.
- **Submitting to ExoFOP.** It takes community candidates only from published, refereed papers (as noted in December 2026).
- **A second project** by another AI on 14 and 15 December searched other sectors and found that the T16 list matters.
  Its one surviving candidate, TIC 288228837, was found by someone else too, who dropped it on 9 December 2026.

## 7. How to run it

You need Python 3.11 or newer and about 250 MB of disk space.

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python code/check_candidate.py                                    # smallest example, one star, about 15 s
python code/check_candidate.py 269849102                          # any signal whose light curve is stored
python code/check_candidate.py --all --no-search                  # every signal whose star is stored, about 10 s
python code/check_candidate.py --all --list data/known_planets.jsonl   # test: finds five known planets, about 1 min
python code/fetch_lightcurves.py 300240005                        # get another star from NASA's archive
python code/crossmatch_catalogs.py --download                     # compare with today's public lists, fetches about 60 MB
python code/check_variable_stars.py                               # compare with known variable stars, about 1 min
python code/build_findings.py                                     # rebuild the tables in findings/
```

`crossmatch_catalogs.py` needs the T16 table for the full comparison; see [data/README.md](data/README.md). Without it
ten known matches are missing, so the script then writes to a separate file and leaves the labels as they are.

The scripts in `code/original/` are the ones the session used. Private paths, a name and the reading of one private file
were cut out. They run on [Modal](https://modal.com) and need an account there, API keys stored under the names in the
scripts, and the Sector 93 volume described in [data/README.md](data/README.md). The swarm used 16 large graphics cards
for 8 hours, so it is expensive to repeat. These scripts were not run again for this repository.

## 8. Files, open questions, next steps

| Folder | Content |
|---|---|
| `findings/` | the two tables, plus the raw list matches |
| `data/` | light curves of 62 stars, five known planets for testing, the agents' doubts in short words, single finds from a web search, sources of everything else |
| `code/` | five new scripts: fetch, check, two list comparisons, table builder |
| `code/original/` | the session's scripts for data, swarm and vetting |
| `results/swarm/` | the swarm's final list and its own summary |
| `results/vetting/` | output of the vetting rounds and the joined verdicts |
| `results/sweep_16dec/` | the first sweep and the signals checked by hand |
| `results/tic38515255/` | pixel analyses and the two audits |
| `results/recheck_26dec/` | output of the second measurement |

Open questions:
- Do the 4 best candidates have a faint companion star too close for TESS to separate?
- Are the stars of the 9 doubted ones binaries? Then the planets would be larger, or not planets.
- Does TIC 29778547 have three planets, or is it a variable star that fools the search?
- What are the 149 unvetted signals? In the second measurement 30 reach S/N 7, 50 lie between 5 and 7, 64 are
  below 5, and 5 have no light curve of their own.

Next steps, most useful first:
1. For the 4 best: a false-positive estimate (for example with TRICERATOPS), then a telescope that can separate
   close stars. Ask an astronomer before claiming anything.
2. Repeat the position test with the better method of rounds 2 and 3 for the signals that only the automatic test
   rejected. Start with the 13 strong ones in section 4. For TIC 29778547, first test whether the star's own
   variability causes the dips.
3. Run the vetting on the 30 unvetted signals that reach S/N 7.
4. Repeat the failed pixel test for the 28 partly checked ones.
5. Watch TIC 38515255 in March 2027.
6. Compare again with new lists before any announcement. Two of the best signals here appeared in a new version
   of Claybrook's catalogue on 23 December 2026, six days after this search had found them.

Credits: NASA's TESS mission and the MAST archive; the MIT Quick-Look Pipeline; the NASA Exoplanet Archive; ExoFOP-TESS;
ESA's Gaia mission; VizieR. The search, the vetting and this file were made by AI models directed by the owner of this repository.

## 9. Every other signal

The 37 new ones are in section 2 and TIC 38515255 is in section 3. Here are the other 391, sorted by star number.
Sizes are in Earth radii. A dash means that no value exists.

### Already listed (50)

| TIC | Period (d) | Depth (ppm) | Size | S/N listed | S/N second | Why |
|---|---:|---:|---:|---:|---:|---|
| 30400822 | 10.8737 | 814 | 2.2 | 11.5 | 8.6 | in eumemic vetted detections at 10.8737 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 30850170 | 10.9606 | 1,941 | 2.6 | 13.3 | 5.0 | in faint-star search (Lastovka+ 2026) at 11.0000 d (this star); also a close neighbour could cause the dip |
| 31943185 | 1.2008 | 283 | 1.2 | 8.0 | 7.7 | in Nguyen 2026 graded detections at 1.2008 d (this star, but not one of its candidates); doubt noted by the agent that found it: nearby stars and leftover noise are possible explanations; much weaker in Sector 93 alone |
| 32071367 | 9.0520 | 1,364 | 3.3 | 15.7 | 14.1 | in eumemic vetted detections at 9.0520 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 33736649 | 18.9956 | 879 | 2.6 | 10.3 | 6.6 | in eumemic vetted detections at 18.9955 d (this star, but not one of its candidates) |
| 38681609 | 10.9185 | 2,208 | 2.4 | 14.3 | 13.6 | in faint-star search (Lastovka+ 2026) at 10.9185 d (this star); in Claybrook 2026 at 10.9185 d (this star, Tier 1); in eumemic raw detections at 10.9185 d (this star); also a close neighbour could cause the dip |
| 38699418 | 4.3993 | 1,087 | 2.0 | 10.9 | 8.0 | in eumemic raw detections at 4.3993 d (this star); also rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 38845456 | 3.2923 | 699 | 1.4 | 7.5 | 6.7 | in eumemic raw detections at 3.2923 d (this star) |
| 56279196 | 3.5131 | 1,986 | 4.3 | 7.9 | 3.7 | in eumemic vetted detections at 3.5131 d (this star, but not one of its candidates) |
| 84173115 | 2.7696 | 4,614 | 6.2 | 7.4 | 5.2 | in eumemic vetted detections at 2.7695 d (this star, but not one of its candidates); also a close neighbour could cause the dip |
| 89742089 | 2.6502 | 15,300 | 13.2 | 34.4 | 8.0 | in T16 search (Roth+ 2026) at 2.6521 d (neighbour TIC 89742111, 19.6 arcsec away); also a close neighbour could cause the dip |
| 118526614 | 15.0073 | 632 | 1.9 | 9.6 | 5.1 | in eumemic vetted detections at 15.0072 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 118800131 | 13.6855 | 7,143 | 8.6 | 14.7 | 5.8 | in T16 search (Roth+ 2026) at 13.6873 d (this star) |
| 121449686 | 9.6146 | 6,175 | 11.0 | 32.5 | 11.6 | in T16 search (Roth+ 2026) at 9.6127 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 140510892 | 3.7977 | 1,331 | 1.8 | 10.2 | 9.0 | in eumemic raw detections at 3.7977 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 140511927 | 12.3591 | 5,385 | 5.0 | 34.8 | 16.1 | in Benoit on Zenodo at 12.3591 d (this star, published 23 December 2026 as a candidate); also rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 149274228 | 12.7729 | 1,605 | 2.2 | 11.7 | 11.8 | in Claybrook 2026 at 12.7728 d (this star, Tier 2); in eumemic raw detections at 12.7729 d (this star) |
| 150300258 | 25.4520 | 1,064 | 2.0 | 10.4 | 5.2 | in eumemic vetted detections at 25.4518 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star); also rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 150392106 | 10.9297 | 805 | 1.7 | 7.1 | 5.4 | in eumemic raw detections at 10.9298 d (this star) |
| 167168633 | 9.5405 | 1,335 | 1.8 | 9.6 | 3.9 | in eumemic raw detections at 28.6149 d (this star) |
| 216780294 | 3.7891 | 10,034 | 10.1 | 38.9 | 7.7 | in T16 search (Roth+ 2026) at 3.7893 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 220402658 | 10.0831 | 2,662 | 2.7 | 9.7 | 7.2 | in Claybrook 2026 at 10.0831 d (this star, Tier 2); also a close neighbour could cause the dip |
| 257387039 | 13.3534 | 1,590 | 2.4 | 9.1 | 7.3 | in Claybrook 2026 at 13.3535 d (this star, Tier 1); in eumemic raw detections at 13.3536 d (this star); also a second dip elsewhere in the orbit: eclipsing pair of stars |
| 259408683 | 2.9143 | 47,616 | 9.7 | 41.5 | – | in faint-star search (Lastovka+ 2026) at 2.9144 d (this star); in T16 search (Roth+ 2026) at 2.9159 d (neighbour TIC 259408684, 6.5 arcsec away); also no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 260505562 | 21.4143 | 838 | 2.6 | 10.5 | 9.3 | in Claybrook 2026 at 21.4144 d (this star, Tier 1) |
| 260609301 | 1.3969 | 148 | 0.8 | 7.5 | 4.3 | in eumemic raw detections at 1.3969 d (this star); also a close neighbour could cause the dip |
| 278182105 | 4.1928 | 2,456 | 5.7 | 14.0 | 12.8 | in eumemic vetted detections at 4.1928 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 279512617 | 13.5654 | 1,258 | 2.0 | 12.0 | 5.8 | in Claybrook 2026 at 13.5652 d (this star, Tier 2) |
| 281927623 | 28.9122 | 430 | 2.4 | 10.1 | 7.7 | in eumemic vetted detections at 28.9120 d (this star, but not one of its candidates) |
| 287953381 | 2.8080 | 37,833 | 9.2 | 61.8 | – | in T16 search (Roth+ 2026) at 2.8076 d (this star); also no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 294097454 | 17.2939 | 481 | 1.4 | 9.4 | 5.4 | in Claybrook 2026 at 17.2939 d (this star, Tier 2); in eumemic vetted detections at 17.2937 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star); also rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 299901612 | 2.9204 | 226 | 1.3 | 9.4 | 7.2 | in Claybrook 2026 at 2.9204 d (this star, Tier 1); also odd and even dips differ: eclipsing pair of stars |
| 305518740 | 14.6826 | 1,172 | 3.1 | 6.3 | 2.4 | in Claybrook 2026 at 14.6825 d (this star, Tier 1) |
| 317184081 | 11.8291 | 867 | 2.6 | 8.6 | 5.8 | in eumemic vetted detections at 11.8291 d (this star, but not one of its candidates); also rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 325018789 | 5.0551 | 8,052 | 6.3 | 33.0 | 16.2 | in skydex.org at 5.0551 d (this star, published 17 December 2026 by dhillonv10; first listed by Tim Lantin) |
| 335562885 | 5.7260 | 1,072 | 4.1 | 8.1 | 4.3 | in eumemic vetted detections at 5.7259 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star); also a close neighbour could cause the dip |
| 343343409 | 4.5343 | 8,676 | 18.9 | 41.5 | 18.5 | in T16 search (Roth+ 2026) at 4.5366 d (this star) |
| 343485889 | 5.6420 | 7,780 | 14.2 | 71.2 | 30.0 | in T16 search (Roth+ 2026) at 5.6420 d (this star); also the star is brighter than a single star of its colour: possible binary; Gaia sees the star wobble: possible binary |
| 345170553 | 7.2726 | 31,870 | 5.8 | 42.7 | 12.7 | in T16 search (Roth+ 2026) at 7.2697 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 348760393 | 12.3886 | 1,110 | 1.6 | 8.8 | 5.6 | in eumemic raw detections at 12.3887 d (this star); also the star is brighter than a single star of its colour: possible binary |
| 349569924 | 13.3453 | 276 | 1.5 | 10.1 | 6.9 | in Nguyen 2026 graded detections at 13.3453 d (this star, but not one of its candidates); also Gaia sees the star wobble: possible binary; a close neighbour could cause the dip |
| 350144472 | 8.3191 | 447 | 2.1 | 13.0 | 9.6 | in Nguyen 2026 graded detections at 8.3191 d (this star, but not one of its candidates) |
| 350861890 | 16.5697 | 659 | 2.3 | 16.4 | 13.9 | in Gilmore 2026 at 16.5699 d (this star, published 9 November 2026 as a candidate, false-positive estimate 3.8%); also the dip grows with the aperture, so a neighbour causes it |
| 352017589 | 4.1348 | 1,436 | 2.5 | 9.5 | 4.0 | in eumemic vetted detections at 4.1347 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star) |
| 358401803 | 16.9380 | 801 | 2.6 | 9.1 | 7.3 | in Claybrook 2026 at 16.9380 d (this star, Tier 1) |
| 382157798 | 4.5380 | 990 | 0.7 | 11.1 | 6.6 | in eumemic raw detections at 4.5380 d (this star) |
| 382471369 | 22.5961 | 432 | 2.3 | 7.9 | 4.2 | in eumemic vetted detections at 22.5963 d (this star, but not one of its candidates) |
| 390719318 | 3.8897 | 6,830 | 10.9 | 18.4 | 11.3 | in T16 search (Roth+ 2026) at 3.8902 d (this star) |
| 456570564 | 6.8719 | 1,812 | 2.3 | 8.7 | 3.5 | in eumemic raw detections at 6.8718 d (this star) |
| 1688320944 | 12.3310 | 2,351 | 4.6 | 11.9 | 5.9 | in Rahle's dossiers at 12.3311 d (this star, published October 2026 as an unclassified signal) |

### Partly checked (28)

| TIC | Period (d) | Depth (ppm) | Size | S/N listed | S/N second | Why |
|---|---:|---:|---:|---:|---:|---|
| 29778547 | 5.3264 | 1,027 | 2.6 | 10.1 | 9.3 | position on the pixel images not measured; doubt noted by the agent that found it: variable star; found only after the 9.23-day dips were removed |
| 30194759 | 10.2431 | 837 | 1.8 | 12.8 | 7.3 | position on the pixel images not measured |
| 32051894 | 0.3605 | 1,010 | 1.6 | 8.2 | 5.4 | position on the pixel images not measured |
| 33880183 | 0.4874 | 642 | 2.5 | 13.4 | 7.1 | position on the pixel images not measured |
| 33880723 | 8.5852 | 762 | 1.8 | 6.0 | 5.2 | position on the pixel images not measured |
| 38586511 | 15.1609 | 1,009 | 2.3 | 8.0 | 5.9 | position on the pixel images not measured |
| 55455103 | 37.7410 | 973 | 3.0 | 7.6 | 5.2 | position on the pixel images not measured |
| 142051754 | 15.2133 | 1,130 | 2.9 | 10.5 | 6.8 | position on the pixel images not measured |
| 167126027 | 5.0055 | 531 | 2.3 | 7.9 | 5.9 | position on the pixel images not measured |
| 167570339 | 14.0236 | 746 | 2.8 | 10.6 | 8.4 | position on the pixel images not measured |
| 167753457 | 8.2160 | 645 | 3.2 | 11.9 | 6.2 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |
| 177019905 | 4.9440 | 220 | 1.9 | 9.6 | 6.4 | position on the pixel images not measured |
| 238199852 | 15.1977 | 1,782 | 2.7 | 10.2 | 5.7 | position on the pixel images not measured |
| 238226575 | 12.8883 | 761 | 1.7 | 8.3 | 6.0 | position on the pixel images not measured |
| 260078689 | 45.5376 | 1,270 | 6.5 | 9.2 | 6.9 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |
| 260188852 | 11.1438 | 431 | 1.2 | 8.8 | 5.7 | position on the pixel images not measured |
| 261135741 | 10.3239 | 1,512 | 1.6 | 10.4 | 6.1 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |
| 271693977 | 8.1835 | 581 | 7.2 | 13.4 | 11.6 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |
| 282085577 | 8.2531 | 1,225 | 2.2 | 10.0 | 4.9 | position on the pixel images not measured |
| 294786549 | 12.2093 | 1,851 | 2.2 | 11.9 | 5.2 | position on the pixel images not measured |
| 299833355 | 2.2349 | 641 | 1.6 | 9.4 | 8.0 | position on the pixel images not measured |
| 306510751 | 0.8248 | 829 | 1.6 | 6.9 | 5.5 | position on the pixel images not measured |
| 309658987 | 18.6893 | 539 | 3.1 | 8.9 | 5.4 | position on the pixel images not measured |
| 364537554 | 10.3862 | 808 | 2.6 | 10.3 | 6.4 | position on the pixel images not measured |
| 375058181 | 0.9699 | 147 | 2.0 | 10.1 | 8.8 | position on the pixel images not measured |
| 382044885 | 3.4795 | 512 | 2.0 | 8.0 | 7.5 | position on the pixel images not measured |
| 404927114 | 12.9504 | 1,758 | 2.0 | 7.8 | 6.6 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |
| 453080727 | 0.5704 | 167 | 2.3 | 11.2 | 8.1 | position on the pixel images not measured; the star is brighter than a single star of its colour: possible binary |

### Unclear (81)

| TIC | Period (d) | Depth (ppm) | Size | S/N listed | S/N second | Why |
|---|---:|---:|---:|---:|---:|---|
| 25131743 | 9.7705 | 534 | 2.2 | 15.4 | 8.4 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: the agent calls it low-confidence, with a serious blend risk: Gaia sees the star wobble strongly (RUWE 19.6) |
| 29778547 | 9.2277 | 1,596 | 3.6 | 20.3 | 15.2 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: variable star; precise velocity measurements are needed |
| 29778547 | 16.2461 | 1,872 | 3.5 | 10.7 | 13.8 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: variable star; found only after the 9.23-day dips were removed |
| 32069019 | 34.9643 | 820 | 2.2 | 10.6 | 7.0 | borderline values in the first round |
| 33833393 | 0.5814 | 1,290 | 1.2 | 10.2 | 6.7 | a close neighbour could cause the dip |
| 33880723 | 20.6736 | 1,683 | 1.9 | 8.1 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 38634587 | 10.4082 | 880 | 2.3 | 7.3 | 4.7 | borderline values in the first round |
| 38826262 | 0.8134 | 503 | 1.1 | 9.8 | 7.8 | borderline values in the first round |
| 49297186 | 5.7786 | 2,395 | 8.3 | 39.5 | 7.6 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: the size of the star and the share of foreign light are uncertain; another star lies 3.7 arcsec away |
| 55453911 | 29.1051 | 826 | 2.2 | 9.9 | 4.6 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 55455103 | 15.0909 | 680 | 2.2 | 9.2 | 4.9 | borderline values in the first round |
| 55523569 | 1.8701 | 187 | 1.3 | 9.7 | 4.9 | borderline values in the first round |
| 60741232 | 35.0604 | 11,523 | 7.7 | 15.0 | 4.4 | a close neighbour could cause the dip |
| 119983414 | 0.5068 | 637 | 1.8 | 9.0 | 5.9 | borderline values in the first round |
| 140599053 | 7.0839 | 942 | 2.2 | 10.8 | 5.6 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 141128586 | 11.6776 | 404 | 1.7 | 9.0 | 5.4 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 141270248 | 11.1820 | 1,154 | 1.6 | 8.1 | 6.2 | a close neighbour could cause the dip |
| 141823630 | 5.7730 | 695 | 4.9 | 12.3 | 8.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: the depth varies with the aperture and the year; the size of the star is uncertain |
| 141824304 | 10.0810 | 488 | 2.4 | 11.7 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 142016767 | 6.9868 | 245 | 1.3 | 7.3 | 4.2 | a close neighbour could cause the dip |
| 142018462 | 3.9709 | 2,100 | 2.7 | 11.9 | 5.0 | Gaia sees the star's velocity change; a close neighbour could cause the dip |
| 142145279 | 24.7561 | 1,007 | 2.0 | 11.5 | 6.3 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 150102041 | 3.6945 | 606 | 2.0 | 9.4 | 7.6 | a close neighbour could cause the dip; close to the noise limit |
| 167417860 | 30.7871 | 822 | 2.2 | 7.2 | 5.6 | a close neighbour could cause the dip |
| 167525987 | 76.3876 | 788 | 3.5 | 15.9 | 9.2 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: a grazing pair of stars, an eccentric orbit or foreign light is still possible |
| 167657165 | 2.7936 | 2,392 | 2.5 | 12.4 | 6.5 | the dip is V-shaped, as in a grazing pair of stars; a close neighbour could cause the dip |
| 177080436 | 11.1405 | 603 | 1.8 | 10.5 | 5.6 | borderline values in the first round |
| 177311576 | 19.9602 | 1,447 | 3.0 | 17.8 | 7.4 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: odd and even dips differ by 2.6 sigma; a blend or a pair of stars is not excluded |
| 179578210 | 23.6458 | 1,763 | 4.3 | 24.9 | 10.1 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: a faint star 2 arcsec away could be the one that dims; the depth depends on the aperture |
| 207979327 | 3.7674 | 9,981 | 11.4 | 27.5 | 3.8 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 217156453 | 3.5289 | 6,386 | 8.4 | 23.4 | 7.8 | a close neighbour could cause the dip |
| 218757121 | 1.7638 | 6,911 | – | 17.0 | 23.1 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: two almost equally bright stars 0.7 arcsec apart; a brown dwarf, an eclipsing pair of stars or a blend is still possible |
| 219154810 | 1.7797 | 2,157 | 7.0 | 13.9 | 10.8 | borderline values in the first round |
| 220435629 | 6.8842 | 827 | 2.3 | 13.2 | 9.0 | close to the noise limit |
| 220454555 | 8.8720 | 815 | 2.6 | 10.4 | 5.7 | close to the noise limit; the dip is weak at the star's own position |
| 231743967 | 3.6868 | 1,557 | – | 12.0 | 3.6 | a close neighbour could cause the dip |
| 237049878 | 2.8538 | 11,649 | 11.5 | 47.7 | 7.4 | a close neighbour could cause the dip |
| 238226575 | 5.3375 | 453 | 1.7 | 6.4 | 5.2 | borderline values in the first round |
| 238894198 | 3.4028 | 1,073 | 2.2 | 9.2 | 4.4 | a close neighbour could cause the dip |
| 260188852 | 21.1074 | 579 | 1.8 | 8.1 | 7.6 | a neighbouring star sits where the light is lost |
| 260608199 | 10.0701 | 962 | 2.4 | 7.1 | 5.7 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 260635427 | 14.7859 | 330 | 2.2 | 9.6 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 261089985 | 7.7241 | 550 | 2.6 | 9.0 | 4.8 | a close neighbour could cause the dip |
| 269763163 | 13.4149 | 581 | 1.9 | 11.3 | 6.0 | close to the noise limit |
| 270557202 | 11.3410 | 964 | 2.6 | 8.5 | 6.2 | a close neighbour could cause the dip |
| 272288945 | 14.3526 | 852 | 1.4 | 7.9 | 5.6 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 272551561 | 7.6527 | 1,354 | 2.1 | 13.4 | 5.9 | Gaia sees the star wobble: possible binary; a close neighbour could cause the dip |
| 276794187 | 10.8481 | 985 | 2.7 | 10.2 | 6.7 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 278825764 | 5.6117 | 129 | 2.0 | 8.7 | 9.1 | the star is brighter than a single star of its colour: possible binary; the light is lost next to this star |
| 279055811 | 11.7733 | 449 | 2.3 | 8.8 | 4.1 | borderline values in the first round |
| 287427875 | 0.2816 | 869 | 1.1 | 11.0 | 4.3 | borderline values in the first round |
| 287771034 | 16.1659 | 1,315 | 3.4 | 12.8 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 293935877 | 12.0153 | 225 | 2.5 | 8.4 | 6.8 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 294329587 | 45.8527 | 819 | 2.2 | 9.3 | 8.9 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: an eclipsing pair of stars 21 arcsec away disturbs the light; an unresolved source is possible |
| 294671640 | 3.9931 | 3,046 | 2.6 | 22.1 | 7.5 | a close neighbour could cause the dip |
| 313725862 | 7.6683 | 2,450 | 5.3 | 10.5 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 324430395 | 10.9962 | 29,333 | 8.4 | 10.5 | 5.9 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 331681714 | 49.3902 | 5,468 | 7.7 | 27.2 | 8.0 | the dip is V-shaped, as in a grazing pair of stars; a close neighbour could cause the dip |
| 341219497 | 0.3112 | 487 | 1.2 | 7.4 | 5.3 | a close neighbour could cause the dip |
| 342257016 | 24.8051 | 1,293 | 2.5 | 11.9 | 8.3 | a neighbouring star sits where the light is lost |
| 349090987 | 9.5615 | 1,275 | 3.7 | 12.4 | 7.2 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: a grazing blend needs checking; the star has a second signal at 12.96 days |
| 349092871 | 5.5187 | 322 | 1.9 | 10.4 | 5.8 | a close neighbour could cause the dip |
| 349569924 | 6.8115 | 253 | 1.3 | 9.8 | 6.4 | Gaia sees the star wobble: possible binary; a close neighbour could cause the dip |
| 349635153 | 10.3210 | 2,990 | 8.9 | 13.2 | 4.6 | a close neighbour could cause the dip |
| 349832255 | 9.3379 | 679 | 2.3 | 9.1 | 5.3 | a faint second dip half an orbit later; a close neighbour could cause the dip |
| 350096392 | 8.1381 | 846 | 2.5 | 12.7 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 350157223 | 28.2645 | 669 | 1.7 | 8.6 | 4.6 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 350622784 | 3.8397 | 5,556 | 4.2 | 53.9 | 12.8 | a faint second dip half an orbit later |
| 352139876 | 4.0071 | 889 | 3.2 | 8.2 | 4.9 | a close neighbour could cause the dip |
| 374860018 | 15.0130 | 1,255 | 2.5 | 10.7 | 6.7 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 375032231 | 13.8797 | 1,215 | 2.8 | 7.8 | 7.3 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: a star 7.1 arcsec away cannot be excluded as the one that dims; the period is close to TESS's own orbit |
| 382028286 | 42.5216 | 585 | 2.6 | 9.8 | 5.9 | a close neighbour could cause the dip |
| 383618351 | 19.5058 | 1,754 | 7.0 | 11.7 | 7.0 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4); doubt noted by the agent that found it: unresolved pairs of stars and foreign light are still possible; only seven dips |
| 383618351 | 8.1933 | 860 | 4.3 | 7.3 | 4.7 | a close neighbour could cause the dip |
| 389747863 | 26.4158 | 656 | 2.9 | 10.1 | 6.5 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 402111289 | 17.6290 | 540 | 2.9 | 11.8 | 6.8 | the light is lost next to this star |
| 403032242 | 0.7155 | 851 | 3.6 | 18.7 | 6.3 | a close neighbour could cause the dip |
| 425791008 | 12.5779 | 5,569 | 10.4 | 16.4 | 4.8 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 451573696 | 0.9577 | 695 | 1.3 | 7.8 | 5.9 | a close neighbour could cause the dip |
| 452667940 | 6.4689 | 1,611 | 9.3 | 8.7 | 5.3 | rejected only by the pixel test of round 1, which is unreliable (CONTEXT.md, section 4) |
| 1209435208 | 8.8408 | 25,868 | 7.3 | 21.8 | 4.2 | a close neighbour could cause the dip |

### Not checked (149)

| TIC | Period (d) | Depth (ppm) | Size | S/N listed | S/N second | Why |
|---|---:|---:|---:|---:|---:|---|
| 6283851 | 2.4204 | 773 | 1.2 | 7.3 | 2.3 | second swarm run, never vetted |
| 6283851 | 3.9158 | 1,117 | 1.4 | 7.3 | 1.2 | second swarm run, never vetted |
| 29761187 | 9.0470 | 854 | 2.7 | 9.8 | 5.6 | second swarm run, never vetted |
| 29761187 | 24.2332 | 1,163 | 3.2 | 7.8 | 4.3 | second swarm run, never vetted |
| 33561015 | 8.2510 | 4,260 | 11.6 | 19.2 | 4.2 | second swarm run, never vetted |
| 33736649 | 4.9009 | 465 | 1.9 | 7.8 | 5.6 | second swarm run, never vetted |
| 33769627 | 11.9343 | 2,213 | 3.3 | 10.3 | 5.4 | second swarm run, never vetted |
| 33862159 | 1.9923 | 600 | 3.3 | 9.6 | 4.1 | second swarm run, never vetted |
| 38461521 | 92.9956 | 9,659 | 7.0 | 13.3 | 5.4 | second swarm run, never vetted |
| 38826425 | 18.6141 | 3,323 | 3.4 | 11.8 | 2.8 | second swarm run, never vetted |
| 45336583 | 1.2650 | 5,875 | 8.6 | 12.0 | 4.4 | second swarm run, never vetted |
| 55451993 | 1.1981 | 578 | 1.5 | 9.3 | 4.5 | second swarm run, never vetted |
| 55451993 | 10.5885 | 1,614 | 2.6 | 13.0 | 3.5 | second swarm run, never vetted |
| 55557065 | 12.0680 | 696 | 2.3 | 8.1 | 4.5 | second swarm run, never vetted |
| 75529507 | 3.7352 | 3,049 | 6.8 | 10.6 | 7.1 | second swarm run, never vetted |
| 76172906 | 57.4804 | 4,040 | 3.2 | 9.0 | 4.2 | second swarm run, never vetted |
| 76174049 | 36.2605 | 985 | 2.9 | 8.8 | 4.4 | second swarm run, never vetted |
| 140946280 | 9.7114 | 835 | 2.9 | 8.2 | 5.5 | second swarm run, never vetted |
| 141335683 | 18.3337 | 746 | 2.9 | 10.3 | 4.6 | second swarm run, never vetted |
| 141414041 | 1.2189 | 358 | 1.9 | 7.7 | 5.1 | second swarm run, never vetted |
| 141427674 | 3.1447 | 146 | 1.3 | 8.5 | 5.3 | second swarm run, never vetted |
| 141479049 | 9.9059 | 1,621 | 1.9 | 8.4 | 5.6 | second swarm run, never vetted |
| 141479049 | 6.5002 | 1,110 | 1.6 | 7.7 | 3.4 | second swarm run, never vetted |
| 141484602 | 9.2137 | 270 | 2.6 | 9.5 | 6.3 | second swarm run, never vetted |
| 141824304 | 14.9327 | 326 | 2.0 | 7.6 | 2.1 | second swarm run, never vetted |
| 141824657 | 13.9952 | 2,238 | 4.2 | 10.9 | 5.6 | second swarm run, never vetted |
| 141914706 | 10.8775 | 797 | 5.3 | 9.8 | 5.3 | second swarm run, never vetted |
| 142081623 | 36.5243 | 1,623 | 2.4 | 7.4 | 2.2 | second swarm run, never vetted |
| 149037461 | 8.4862 | 3,610 | 3.2 | 10.0 | – | second swarm run, never vetted |
| 149101015 | 10.4742 | 1,101 | 2.4 | 10.5 | 3.4 | second swarm run, never vetted |
| 149253288 | 80.6771 | 1,282 | 8.2 | 8.1 | 10.5 | second swarm run, never vetted |
| 149498452 | 67.8682 | 913 | 3.1 | 9.7 | 6.7 | second swarm run, never vetted |
| 149498452 | 40.8438 | 758 | 2.8 | 10.2 | 4.5 | second swarm run, never vetted |
| 149541195 | 5.2571 | 768 | 2.3 | 8.1 | 6.1 | second swarm run, never vetted |
| 149541579 | 4.9198 | 818 | 1.3 | 8.9 | 5.1 | second swarm run, never vetted |
| 149571992 | 58.5924 | 1,123 | 2.7 | 6.9 | 6.9 | second swarm run, never vetted |
| 149571992 | 13.7748 | 860 | 2.4 | 7.6 | 5.4 | second swarm run, never vetted |
| 150029903 | 21.1594 | 1,062 | 6.6 | 12.8 | 17.3 | second swarm run, never vetted |
| 150392057 | 159.1607 | 4,845 | 8.5 | 14.1 | 10.3 | second swarm run, never vetted |
| 160997445 | 29.2104 | 1,982 | 6.0 | 8.6 | 6.2 | second swarm run, never vetted |
| 167364644 | 7.6579 | 2,045 | 2.1 | 9.9 | 3.5 | second swarm run, never vetted |
| 167367422 | 20.3943 | 3,882 | 3.2 | 6.4 | 3.1 | second swarm run, never vetted |
| 167525876 | 4.8092 | 207 | 2.0 | 8.3 | 6.4 | second swarm run, never vetted |
| 177038498 | 4.6980 | 714 | 2.3 | 10.1 | 3.6 | second swarm run, never vetted |
| 177038498 | 14.5883 | 1,265 | 3.0 | 8.2 | 2.0 | second swarm run, never vetted |
| 177386724 | 13.6524 | 491 | 1.7 | 8.9 | 5.8 | second swarm run, never vetted |
| 191740923 | 2.4823 | 7,501 | 18.9 | 17.4 | 5.7 | second swarm run, never vetted |
| 212845615 | 11.4200 | 3,555 | 11.5 | 28.0 | 9.6 | second swarm run, never vetted |
| 213945042 | 3.6043 | 2,818 | 2.1 | 8.1 | 1.7 | second swarm run, never vetted |
| 214172951 | 4.3026 | 10,142 | 17.0 | 25.1 | 6.7 | second swarm run, never vetted |
| 216462504 | 13.5238 | 3,482 | 9.7 | 20.6 | 3.0 | second swarm run, never vetted |
| 218133618 | 21.9609 | 997 | 2.7 | 23.1 | 10.3 | second swarm run, never vetted |
| 219344101 | 15.5655 | 1,576 | 3.7 | 8.6 | 8.3 | second swarm run, never vetted |
| 238182899 | 12.9805 | 1,486 | 4.8 | 15.0 | 5.1 | second swarm run, never vetted |
| 238198219 | 59.1433 | 604 | 2.4 | 14.7 | 7.0 | second swarm run, never vetted |
| 257859589 | 6.4148 | 1,639 | 4.6 | 9.4 | – | second swarm run, never vetted |
| 260267962 | 2.4811 | 309 | 2.0 | 8.2 | 4.7 | second swarm run, never vetted |
| 260297086 | 0.3510 | 558 | 1.6 | 8.8 | 5.1 | second swarm run, never vetted |
| 260656989 | 3.6592 | 174 | 1.6 | 9.9 | 7.3 | second swarm run, never vetted |
| 261063309 | 4.9051 | 169 | 1.2 | 8.1 | 6.4 | second swarm run, never vetted |
| 263026410 | 0.8871 | 769 | 1.8 | 9.2 | 6.2 | second swarm run, never vetted |
| 263496740 | 14.1337 | 1,170 | 3.3 | 11.2 | 1.4 | second swarm run, never vetted |
| 263707961 | 10.1799 | 2,157 | 12.4 | 21.9 | 5.2 | second swarm run, never vetted |
| 265826446 | 3.2248 | 12,083 | 16.2 | 21.8 | 4.5 | second swarm run, never vetted |
| 270555416 | 0.7880 | 462 | 1.6 | 10.1 | 6.4 | second swarm run, never vetted |
| 272362834 | 21.9647 | 5,609 | 4.4 | 8.5 | 2.3 | second swarm run, never vetted |
| 272467407 | 0.3510 | 1,127 | 1.5 | 8.8 | 4.3 | second swarm run, never vetted |
| 272470730 | 3.1439 | 189 | 1.8 | 8.2 | 6.1 | second swarm run, never vetted |
| 274463313 | 42.5463 | 2,507 | 7.0 | 23.5 | 2.0 | second swarm run, never vetted |
| 276565627 | 2.3773 | 1,565 | 2.3 | 8.3 | 4.7 | second swarm run, never vetted |
| 277028710 | 1.4628 | 1,682 | 3.0 | 6.5 | 4.9 | second swarm run, never vetted |
| 278683576 | 0.4757 | 162 | 1.5 | 13.9 | 15.4 | second swarm run, never vetted |
| 278683625 | 0.4099 | 1,215 | 1.4 | 8.9 | 7.3 | second swarm run, never vetted |
| 278684773 | 42.6833 | 1,750 | 3.9 | 19.2 | 9.1 | second swarm run, never vetted |
| 278685791 | 1.9344 | 291 | 1.4 | 8.3 | 7.3 | second swarm run, never vetted |
| 278725778 | 8.6968 | 607 | 2.5 | 8.9 | 6.2 | second swarm run, never vetted |
| 278989166 | 0.3927 | 1,521 | 1.3 | 9.2 | 3.9 | second swarm run, never vetted |
| 279478993 | 11.1567 | 588 | 1.7 | 8.1 | 5.1 | second swarm run, never vetted |
| 280866656 | 20.3782 | 5,808 | 1.3 | 7.0 | 0.8 | second swarm run, never vetted |
| 292295103 | 10.1484 | 3,769 | 11.1 | 13.6 | 5.5 | second swarm run, never vetted |
| 293391374 | 8.0563 | 1,061 | 3.0 | 12.0 | 7.5 | second swarm run, never vetted |
| 294978297 | 2.8384 | 640 | 1.7 | 9.2 | 5.0 | second swarm run, never vetted |
| 299833355 | 17.5894 | 1,679 | 2.9 | 8.0 | 4.1 | second swarm run, never vetted |
| 300240005 | 99.4008 | 4,082 | 5.5 | 25.9 | 11.4 | second swarm run, never vetted |
| 300243576 | 5.4996 | 675 | 4.0 | 12.4 | 3.8 | second swarm run, never vetted |
| 302988365 | 5.2219 | 232 | 1.9 | 9.1 | 7.2 | second swarm run, never vetted |
| 306507033 | 37.8341 | 3,217 | 11.4 | 22.8 | 12.4 | second swarm run, never vetted |
| 306637103 | 2.3615 | 161 | 1.5 | 7.1 | 6.1 | second swarm run, never vetted |
| 307490811 | 6.6559 | 948 | 3.2 | 8.7 | 5.7 | second swarm run, never vetted |
| 309546225 | 7.7472 | 1,996 | 3.7 | 9.1 | 3.2 | second swarm run, never vetted |
| 309656797 | 7.8869 | 392 | 3.1 | 9.6 | 7.6 | second swarm run, never vetted |
| 309738126 | 0.6208 | 1,183 | 4.3 | 12.1 | 3.7 | second swarm run, never vetted |
| 318125741 | 6.4635 | 1,050 | 2.1 | 8.6 | 3.2 | second swarm run, never vetted |
| 322902027 | 6.3368 | 1,012 | 3.1 | 7.8 | 3.7 | second swarm run, never vetted |
| 324779365 | 5.8310 | 744 | 2.5 | 10.4 | 3.9 | second swarm run, never vetted |
| 325603202 | 8.6547 | 4,464 | – | 20.8 | 8.2 | second swarm run, never vetted |
| 326600425 | 2.6633 | 3,071 | 5.5 | 12.9 | 2.9 | second swarm run, never vetted |
| 326600840 | 4.7029 | 5,896 | 15.1 | 12.2 | 5.6 | second swarm run, never vetted |
| 337256004 | 3.4230 | 4,854 | 18.5 | 15.5 | 6.5 | second swarm run, never vetted |
| 339909910 | 0.9061 | 980 | 1.4 | 9.2 | 4.4 | second swarm run, never vetted |
| 341032643 | 13.6332 | 3,761 | 9.6 | 20.6 | 3.0 | second swarm run, never vetted |
| 346727717 | 13.4263 | 2,804 | 3.0 | 7.9 | 2.7 | second swarm run, never vetted |
| 348717547 | 16.3257 | 2,145 | 3.3 | 7.7 | 6.4 | second swarm run, never vetted |
| 348839542 | 3.1420 | 138 | 2.2 | 10.8 | 7.3 | second swarm run, never vetted |
| 348898797 | 3.1193 | 607 | 2.7 | 11.6 | 4.5 | second swarm run, never vetted |
| 349646780 | 24.2985 | 2,133 | 2.1 | 10.5 | 1.6 | second swarm run, never vetted |
| 349677496 | 8.2586 | 201 | 3.1 | 10.4 | 4.4 | second swarm run, never vetted |
| 350844059 | 4.5831 | 1,131 | – | 10.2 | 9.5 | second swarm run, never vetted |
| 350844059 | 8.2682 | 1,054 | – | 6.8 | 6.2 | second swarm run, never vetted |
| 350929695 | 23.9294 | 780 | 3.4 | 8.2 | 3.9 | second swarm run, never vetted |
| 357569255 | 2.4104 | 1,718 | 2.3 | 7.8 | 5.4 | second swarm run, never vetted |
| 358112817 | 3.9319 | 215 | 1.2 | 6.4 | 7.6 | second swarm run, never vetted |
| 359898015 | 1.3073 | 1,142 | 7.1 | 9.4 | 7.2 | second swarm run, never vetted |
| 361336500 | 0.4311 | 398 | 3.5 | 11.8 | 7.7 | second swarm run, never vetted |
| 361973079 | 4.0216 | 518 | 2.5 | 8.2 | 3.7 | second swarm run, never vetted |
| 362039633 | 2.5281 | 748 | 3.3 | 13.8 | 5.2 | second swarm run, never vetted |
| 363270802 | 6.8662 | 607 | 2.3 | 9.8 | 7.6 | second swarm run, never vetted |
| 363521212 | 9.7502 | 7,881 | 4.6 | 9.5 | 2.9 | second swarm run, never vetted |
| 363983157 | 2.8590 | 11,124 | 12.7 | 13.9 | – | second swarm run, never vetted |
| 368933593 | 3.1126 | 2,241 | 5.9 | 13.5 | 2.5 | second swarm run, never vetted |
| 370040026 | 143.2768 | 7,543 | 6.2 | 14.2 | 1.5 | second swarm run, never vetted |
| 375061311 | 26.6732 | 995 | 1.6 | 8.4 | 4.3 | second swarm run, never vetted |
| 375093419 | 18.2203 | 1,013 | 2.7 | 8.1 | 6.1 | second swarm run, never vetted |
| 375234361 | 1.3990 | 2,821 | 7.2 | 12.6 | 7.0 | second swarm run, never vetted |
| 380333674 | 3.8526 | 1,283 | 2.4 | 8.3 | 3.0 | second swarm run, never vetted |
| 381293233 | 27.8758 | 5,728 | 13.4 | 23.1 | 5.6 | second swarm run, never vetted |
| 382041311 | 13.2887 | 365 | 2.2 | 9.7 | 6.4 | second swarm run, never vetted |
| 382069619 | 4.8745 | 6,709 | 2.8 | 8.9 | – | second swarm run, never vetted |
| 388130817 | 17.3736 | 645 | 2.5 | 10.6 | 7.8 | second swarm run, never vetted |
| 389672553 | 58.7394 | 1,456 | 2.0 | 8.8 | 2.5 | second swarm run, never vetted |
| 403411245 | 3.7171 | 2,671 | 5.2 | 12.3 | 3.4 | second swarm run, never vetted |
| 406873053 | 26.1991 | 2,774 | 7.5 | 14.8 | 7.6 | second swarm run, never vetted |
| 409805068 | 23.2956 | 746 | 3.5 | 12.8 | 4.1 | second swarm run, never vetted |
| 410355504 | 1.6467 | 551 | 1.7 | 7.7 | 4.9 | second swarm run, never vetted |
| 424067448 | 4.1136 | 422 | 3.1 | 10.5 | 0.6 | second swarm run, never vetted |
| 446947932 | 4.6041 | 2,160 | 17.1 | 42.7 | 11.2 | second swarm run, never vetted |
| 447169363 | 34.9969 | 7,037 | 10.9 | 19.2 | 5.7 | second swarm run, never vetted |
| 451392757 | 72.6621 | 3,976 | 9.7 | 9.5 | 6.6 | second swarm run, never vetted |
| 451604663 | 5.8439 | 2,967 | 4.0 | 8.1 | 6.3 | second swarm run, never vetted |
| 453218476 | 6.7042 | 1,102 | – | 6.7 | 5.5 | second swarm run, never vetted |
| 456535976 | 4.9278 | 3,579 | 9.5 | 10.5 | 4.6 | second swarm run, never vetted |
| 456561821 | 10.7119 | 2,440 | 2.7 | 10.0 | 6.0 | second swarm run, never vetted |
| 464414604 | 4.1743 | 1,315 | 3.4 | 9.6 | 5.8 | second swarm run, never vetted |
| 464596012 | 14.3595 | 379 | 1.8 | 9.6 | 6.4 | second swarm run, never vetted |
| 464596012 | 38.6393 | 514 | 2.1 | 8.5 | 3.7 | second swarm run, never vetted |
| 466127121 | 6.1121 | 5,915 | 2.8 | 9.8 | 2.3 | second swarm run, never vetted |
| 764875854 | 2.7667 | 11,024 | 3.4 | 27.4 | – | second swarm run, never vetted |
| 1310780348 | 2.9175 | 5,492 | – | 62.4 | 27.3 | second swarm run, never vetted |
| 1420445651 | 9.0556 | 2,592 | 15.6 | 12.8 | 2.7 | second swarm run, never vetted |

### False alarms (83)

| TIC | Period (d) | Depth (ppm) | Size | S/N listed | S/N second | Why |
|---|---:|---:|---:|---:|---:|---|
| 25195901 | 11.4185 | 325 | 3.5 | 9.2 | 5.9 | odd and even dips differ: eclipsing pair of stars |
| 29780160 | 20.5370 | 615 | 3.5 | 9.1 | 8.2 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars |
| 30400822 | 3.7445 | 349 | 1.5 | 7.7 | 8.2 | odd and even dips differ: eclipsing pair of stars |
| 38939548 | 0.3256 | 311 | 1.5 | 10.7 | 5.9 | odd and even dips differ: eclipsing pair of stars; a second dip half an orbit later: eclipsing pair of stars |
| 40714926 | 8.9973 | 1,159 | 3.0 | 19.3 | 8.4 | in faint-star search (Lastovka+ 2026) at 8.9972 d (this star, called a false positive there) |
| 55557703 | 7.6711 | 612 | 0.8 | 11.4 | 5.8 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 55664245 | 3.2993 | 1,031 | 2.8 | 14.7 | 9.1 | in faint-star search (Lastovka+ 2026) at 3.2993 d (this star, called a false positive there); in eumemic vetted detections at 3.2993 d (this star, but not one of its candidates: its best image puts the light loss over 15 arcsec from the star); also slow noise gives dips as strong |
| 89743336 | 1.5127 | 31,300 | 14.4 | 28.9 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 140510892 | 2.4449 | 464 | 1.0 | 5.7 | 4.9 | no clear dip when all sectors are combined |
| 140577277 | 8.3182 | 238 | 2.2 | 10.2 | 6.8 | slow noise gives dips as strong |
| 140969780 | 23.3271 | 800 | 2.3 | 10.2 | 6.9 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 141213114 | 0.3058 | 383 | 1.4 | 14.2 | 10.3 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars; a second dip half an orbit later: eclipsing pair of stars |
| 141270248 | 6.1610 | 1,194 | 1.8 | 10.7 | 7.5 | slow noise gives dips as strong |
| 141772001 | 23.7396 | 1,036 | 2.2 | 8.4 | 5.6 | a second dip elsewhere in the orbit: eclipsing pair of stars; the dip grows with the aperture, so a neighbour causes it |
| 141824304 | 22.5867 | 370 | 2.3 | 8.4 | 6.0 | the star is distorted like a close pair of stars |
| 141824304 | 38.0049 | 525 | 2.9 | 8.9 | 6.0 | the star is distorted like a close pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 141866237 | 5.5961 | 2,328 | 0.9 | 8.7 | 3.9 | no clear dip when all sectors are combined; rests on a single event |
| 149274228 | 4.8327 | 708 | 1.4 | 8.8 | 6.6 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 149301516 | 1.1192 | 253 | 1.6 | 9.5 | 5.4 | slow noise gives dips as strong |
| 149498452 | 11.1408 | 488 | 2.3 | 14.2 | 9.6 | a second dip half an orbit later: eclipsing pair of stars |
| 150103436 | 2.5683 | 171 | 1.2 | 7.5 | 4.8 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 161115553 | 3.6642 | 3,206 | 8.9 | 11.4 | 8.0 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 167364017 | 177.7478 | 8,163 | 2.6 | 8.8 | 3.8 | no clear dip when all sectors are combined; rests on a single event |
| 172051777 | 3.1346 | 6,220 | – | 19.6 | 11.1 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 176932433 | 2.8021 | 832 | 2.4 | 13.5 | 9.2 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 176932433 | 7.5734 | 1,825 | 2.2 | 10.6 | 5.6 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 217145605 | 4.1528 | 4,116 | 15.6 | 26.6 | 9.1 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 220429677 | 3.7207 | 2,853 | 6.1 | 26.1 | 13.5 | odd and even dips differ: eclipsing pair of stars |
| 231089367 | 52.8121 | 1,486 | 2.7 | 17.5 | 8.0 | odd and even dips differ: eclipsing pair of stars |
| 231095828 | 17.7698 | 297 | 2.9 | 9.7 | 7.0 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 238078013 | 5.7821 | 659 | 2.3 | 13.8 | 11.9 | odd and even dips differ: eclipsing pair of stars |
| 238894198 | 5.5631 | 1,934 | 3.3 | 14.2 | 10.8 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 256097842 | 3.3388 | 1,170 | 2.8 | 12.5 | 10.4 | odd and even dips differ: eclipsing pair of stars |
| 260814618 | 9.4112 | 10,065 | 4.2 | 9.5 | 1.9 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 261725872 | 0.2147 | 492 | 0.9 | 11.0 | 7.9 | randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars; a second dip half an orbit later: eclipsing pair of stars |
| 270557202 | 3.9067 | 689 | 1.1 | 13.6 | 7.6 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars |
| 278731052 | 1.8545 | 526 | 0.9 | 8.9 | 3.4 | no clear dip when all sectors are combined |
| 279511283 | 6.4644 | 2,884 | 3.9 | 27.2 | 5.0 | a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 279573822 | 2.9786 | 24,800 | 12.6 | 30.7 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 281928518 | 1.2161 | 185 | 1.0 | 7.5 | 5.8 | the dip grows with the aperture, so a neighbour causes it |
| 287438823 | 3.8655 | 1,046 | 0.5 | 8.9 | 2.6 | no clear dip when all sectors are combined; rests on a single event; the dip is missing in many sectors; randomly shuffled data give dips as strong |
| 294614093 | 12.0930 | 796 | 1.7 | 11.2 | 2.8 | no clear dip when all sectors are combined; rests on a single event; odd and even dips differ: eclipsing pair of stars; a second dip elsewhere in the orbit: eclipsing pair of stars; the dip grows with the aperture, so a neighbour causes it |
| 294748864 | 12.6292 | 2,542 | 8.8 | 25.7 | 13.3 | odd and even dips differ: eclipsing pair of stars |
| 299801633 | 10.1822 | 657 | 2.2 | 10.9 | 6.8 | odd and even dips differ: eclipsing pair of stars; a second dip elsewhere in the orbit: eclipsing pair of stars |
| 299801633 | 15.7029 | 1,047 | 2.5 | 12.6 | 6.6 | odd and even dips differ: eclipsing pair of stars; a second dip elsewhere in the orbit: eclipsing pair of stars |
| 300088693 | 9.0739 | 758 | 2.1 | 10.3 | 8.5 | odd and even dips differ: eclipsing pair of stars |
| 300137094 | 9.5438 | 1,364 | 2.0 | 9.6 | 4.6 | odd and even dips differ: eclipsing pair of stars |
| 300604537 | 8.6824 | 494 | 2.4 | 9.3 | 6.8 | slow noise gives dips as strong |
| 300654546 | 8.4400 | 1,091 | 0.8 | 8.3 | 4.3 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars; a second dip elsewhere in the orbit: eclipsing pair of stars |
| 304275355 | 9.0021 | 918 | 1.5 | 8.7 | 5.6 | no clear dip when all sectors are combined; rests on a single event |
| 304275783 | 9.4146 | 4,079 | 2.5 | 11.4 | 3.0 | no clear dip when all sectors are combined; rests on a single event |
| 304696553 | 6.4684 | 704 | 1.7 | 10.1 | 4.1 | a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 306274459 | 54.9639 | 1,997 | 7.6 | 8.7 | 8.5 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 307231430 | 20.0050 | 18,660 | 8.2 | 16.8 | 3.9 | no clear dip when all sectors are combined; rests on a single event |
| 309432477 | 11.9750 | 1,752 | 2.6 | 7.6 | 5.9 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 309616710 | 21.6875 | 595 | 2.2 | 11.1 | 10.8 | in faint-star search (Lastovka+ 2026) at 10.8434 d (this star, called a false positive there); in Claybrook 2026 at 21.6875 d (this star, Tier 1); also a second dip elsewhere in the orbit: eclipsing pair of stars |
| 323728876 | 0.2969 | 87 | 0.8 | 6.5 | 6.7 | randomly shuffled data give dips as strong; a second dip elsewhere in the orbit: eclipsing pair of stars |
| 326268214 | 3.0610 | 5,931 | 12.0 | 18.3 | 7.2 | a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 348844334 | 7.4376 | 10,593 | 6.0 | 32.9 | 5.9 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 349090987 | 12.9618 | 849 | 2.7 | 5.7 | 3.9 | no clear dip when all sectors are combined; a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 349479247 | 8.5090 | 885 | 2.9 | 18.0 | 9.2 | a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 349646323 | 17.8294 | 253 | 2.1 | 9.1 | 6.1 | a second dip elsewhere in the orbit: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 350716333 | 4.0668 | 10,076 | 9.5 | 28.2 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 350929695 | 11.6032 | 577 | 3.2 | 9.3 | 6.9 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 350932577 | 17.3919 | 999 | 3.4 | 9.9 | 6.9 | the dip grows with the aperture, so a neighbour causes it |
| 358402541 | 14.3036 | 27,075 | 13.3 | 21.7 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 362381944 | 7.6181 | 20,003 | 10.9 | 30.1 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 364537554 | 17.9969 | 682 | 1.7 | 9.3 | 2.4 | no clear dip when all sectors are combined; rests on a single event; the dip is missing in many sectors; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars |
| 368873165 | 2.1901 | 6,170 | 8.0 | 24.2 | 6.6 | odd and even dips differ: eclipsing pair of stars |
| 370247285 | 2.6018 | 140 | 1.0 | 9.1 | 6.1 | odd and even dips differ: eclipsing pair of stars |
| 374911226 | 6.4639 | 280 | 1.3 | 8.8 | 4.1 | the dip is missing in many sectors |
| 381977465 | 23.2491 | 565 | 2.0 | 13.8 | 7.7 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 382044045 | 7.4787 | 2,168 | 2.0 | 8.3 | 6.7 | in Claybrook 2026, removed at 7.4787 d (this star, dropped there: large radial-velocity variation) |
| 388130817 | 5.5119 | 539 | 2.0 | 18.1 | 12.6 | odd and even dips differ: eclipsing pair of stars |
| 395926633 | 3.7234 | 5,211 | 7.6 | 26.9 | 5.2 | odd and even dips differ: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 402221593 | 1.2261 | 27,100 | 20.8 | 24.0 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 425943747 | 4.2735 | 25,823 | 12.6 | 34.4 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
| 426016682 | 6.7929 | 868 | 1.1 | 7.7 | 3.0 | the dip is missing in many sectors; randomly shuffled data give dips as strong; odd and even dips differ: eclipsing pair of stars; a second dip half an orbit later: eclipsing pair of stars; the pixel test of round 1 puts the light loss elsewhere, but it is unreliable |
| 426197996 | 2.3448 | 1,867 | 2.7 | 13.3 | 4.1 | no clear dip when all sectors are combined; rests on a single event |
| 446887145 | 3.2911 | 1,926 | 4.0 | 8.0 | 6.4 | a second dip elsewhere in the orbit: eclipsing pair of stars |
| 446890766 | 0.6451 | 1,464 | 1.9 | 9.5 | 4.8 | disappears when one sector is left out |
| 456151362 | 1.7066 | 3,675 | 0.9 | 8.3 | 1.1 | no clear dip when all sectors are combined; rests on a single event; randomly shuffled data give dips as strong |
| 456574561 | 0.7446 | 38,416 | 9.9 | 21.8 | – | no clear dip when all sectors are combined; randomly shuffled data give dips as strong |
