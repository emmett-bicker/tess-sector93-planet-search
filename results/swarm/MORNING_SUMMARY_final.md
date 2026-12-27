# TESS Sector 93 transit search · Wave 2
Team snapshot from 2026-12-18 04:30 UTC.

**429 distinct candidate signals** in [BEST_PLANETS.jsonl](BEST_PLANETS.jsonl). Entries are follow-up targets and remain subject to astrophysical false positives. I combined duplicate host and period reports. For distinct periods near a simple integer ratio, I also checked epoch alignment before merging possible aliases. Confidence is an agent's ranking, with no common probability calibration. The JSON records give evidence and source-specific limitations. Where a dimming originates on a resolved neighboring star, the candidate can be assigned to that star and the discovery aperture recorded separately.

The current list keeps 262 of 262 signals from the 8-hour search and includes [**167 additions**](agent_01/w2/additions.jsonl) from Wave 2. The [8-hour snapshot](archive_8h/MORNING_SUMMARY.md) remains unchanged.

These signals are distributed over **385 proposed hosts**. Some periods are visible only in other sectors on stars in the supplied sample. The [field checks](agent_01/w2/checks.md) compare transit positions and Gaia measurements of potential contaminants. [Wave 2 evidence from agent 01](agent_01/w2/README.md) includes masked searches for additional signals on candidate hosts.

## Temperate follow-up targets

I could estimate irradiation for 412 of 429 signals. For 409 with both a flux estimate and a temperature in the model range, **6** fall within the conservative one Earth-mass reference limits and **2** more within the broader empirical limits. [All estimates and stellar inputs](agent_01/w2/irradiation.csv) are available for reanalysis. Stellar properties and the identity of the eclipsed star can change these estimates. None of the signals establishes rocky composition or liquid water.

| Proposed TIC and evidence | Period (days) | Radius (Earth) | Flux (Earth) | Reference range | Key limitation |
|---|---:|---:|---:|---|---|
| [280866656](agent_01/w2/tic280866656/README.md) | 20.37825 | 1.26 | 0.316 | Conservative | Marginal moving-star signal. Sector 93 pixels show weak dips and the supplied QLP aperture is flat within noise. |
| [38515255](agent_04/38515255/TIC38515255.png) | 142.79074 | 1.47 | 0.509 | Conservative | No transit expected in Sector 93. The archival depth depends on pixel modeling. |
| [389672553](agent_02/wave2/389672553_58.73943/signal.png) | 58.73943 | 2.03 | 0.684 | Conservative | Nine archival windows. No predicted Sector 93 event. |
| [76172906](agent_11/wave2/76172906/) | 57.48039 | 3.23 | 0.595 | Conservative | Three events. The size estimate is sensitive to dilution. |
| [370040026](agent_02/wave2/370040026_143.27677/signal.png) | 143.27677 | 6.20 | 0.399 | Conservative | Six archival events and only one measured QLP window. Large inferred size. |
| [38461521](agent_03/wave2/results/38461521/review.png) | 92.99561 | 7.05 | 0.753 | Conservative | Six full windows outside Sector 93. Large inferred size. |
| [349646780](agent_02/wave2/349646780_24.29846/signal.png) | 24.29846 | 2.07 | 1.425 | Empirical only | Near the warm empirical edge. Weak in the supplied aperture. |
| [142081623](agent_02/wave2/142081623_36.52432/signal.png) | 36.52432 | 2.42 | 1.138 | Empirical only | See the linked source assessment. |

I used the reported depth and the proposed star's radius to estimate the radius of an undiluted opaque disk. Flux follows from the period, stellar mass, radius and effective temperature, assuming a circular orbit. The calculation uses supplied catalog values when positive and finite, then explicitly reported stellar values where available. The CSV identifies substitutions. For the [Kopparapu et al. (2014) climate model](https://arxiv.org/pdf/1404.5292), the conservative edges correspond to maximum and runaway greenhouse limits. The broader comparison uses the early Mars and recent Venus limits. These reference bands are screening tools, particularly for bodies larger than Earth.

## Wave 2 additions

Sorted by the reporting worker’s follow-up ranking. Separate reductions of the same exposures do not count as new transits.

| TIC | Period (days) | Depth (ppm) | Worker | Evidence |
|---|---:|---:|---|---|
| 300240005 | 99.40079301 | 4082.3 | agent_04 | [agent_04](agent_04/) |
| 446947932 | 4.60406445 | 2160 | agent_12 | [View](agent_12/wave2/446947932/evidence.png) |
| 292295103 | 10.14839527 | 3769.1 | agent_15 | [View](agent_15/w2/292295103/README.md) |
| 118800131 | 13.68547884 | 7143.11 | agent_06 | [View](agent_06/w2/118800131/transits.png) |
| 447169363 | 34.99689649 | 7037 | agent_12 | [View](agent_12/wave2/447169363/evidence.png) |
| 390719318 | 3.88965169 | 6829.82 | agent_08 | [View](agent_08/w2/390719318_3.88965/evidence.png) |
| 341032643 | 13.63318956 | 3761.2 | agent_10 | [View](agent_10/w2/341032643_check136332/evidence.png) |
| 218133618 | 21.96085960 | 997 | agent_13 | [agent_13](agent_13/) |
| 214172951 | 4.30261083 | 10141.5 | agent_04 | [agent_04](agent_04/) |
| 382471369 | 22.59614745 | 432.5 | agent_04 | [agent_04](agent_04/) |
| 274463313 | 42.54634775 | 2507.4 | agent_10 | [View](agent_10/w2/274463313_check425464/evidence.png) |
| 33561015 | 8.25103199 | 4260 | agent_13 | [agent_13](agent_13/) |
| 55451993 | 10.58848168 | 1614 | agent_02 | [View](agent_02/wave2/55451993_10.58848/signal.png) |
| 403411245 | 3.71713277 | 2670.6 | agent_15 | [View](agent_15/w2/403411245/README.md) |
| 306637103 | 2.36145496 | 161.0 | agent_04 | [agent_04](agent_04/) |
| 1420445651 | 9.05563396 | 2592.3 | agent_10 | [View](agent_10/w2/1420445651_check90555/evidence.png) |
| 278684773 | 42.68334919 | 1750 | agent_02 | [View](agent_02/wave2/278684773_42.68335/signal.png) |
| 388130817 | 17.37364218 | 645 | agent_01 | [View](agent_01/w2/tic388130817/README.md) |
| 309546225 | 7.74720304 | 1996.3 | agent_10 | [View](agent_10/w2/309546225_check77472/evidence.png) |
| 380333674 | 3.85261018 | 1283.0 | agent_11 | [agent_11](agent_11/) |
| 375093419 | 18.22030585 | 1013.4 | agent_15 | [View](agent_15/w2/375093419/README.md) |
| 212845615 | 11.42002984 | 3554.963643465964 | agent_16 | [agent_16](agent_16/) |
| 141427674 | 3.14469800 | 145.9 | agent_04 | [agent_04](agent_04/) |
| 352017589 | 4.13477404 | 1436.5 | agent_04 | [agent_04](agent_04/) |
| 263496740 | 14.13370995 | 1169.9 | agent_05 | [agent_05](agent_05/) |
| 238182899 | 12.98052757 | 1486 | agent_07 | [agent_07](agent_07/) |
| 764875854 | 2.76666729 | 11024 | agent_14 | [View](agent_14/764875854.png) |
| 451604663 | 5.84386709 | 2966.8 | agent_15 | [View](agent_15/w2/451604663/README.md) |
| 300243576 | 5.49958207 | 675.1 | agent_04 | [agent_04](agent_04/) |
| 55451993 | 1.19809720 | 578 | agent_02 | [View](agent_02/wave2/55451993_1.19810/signal.png) |
| 33736649 | 18.99555987 | 879 | agent_02 | [View](agent_02/wave2/33736649_18.99556/signal.png) |
| 326600425 | 2.66329570 | 3071.4 | agent_03 | [View](agent_03/wave2/results/326600425/review.png) |
| 150392057 | 159.16074900 | 4845.0 | agent_03 | [View](agent_03/wave2/results/150392057/review.png) |
| 424067448 | 4.11364767 | 421.78 | agent_06 | [View](agent_06/w2/424067448/transits.png) |
| 456570564 | 6.87186925 | 1812 | agent_07 | [agent_07](agent_07/) |
| 260656989 | 3.65923924 | 174.26 | agent_08 | [View](agent_08/w2/260656989_3.65924/evidence.png) |
| 30850170 | 10.96057419 | 1941.0 | agent_10 | [View](agent_10/w2/30850170/evidence.png) |
| 141479049 | 9.90592877 | 1620.9 | agent_10 | [View](agent_10/w2/141479049_pair1/evidence.png) |
| 272467407 | 0.35102493 | 1127.0 | agent_11 | [agent_11](agent_11/) |
| 167367422 | 20.39433721 | 3882.4 | agent_11 | [agent_11](agent_11/) |
| 33769627 | 11.93433119 | 2213 | agent_13 | [agent_13](agent_13/) |
| 33862159 | 1.99230899 | 600 | agent_13 | [agent_13](agent_13/) |
| 281927623 | 28.91222829 | 430 | agent_02 | [View](agent_02/wave2/281927623_28.91223/signal.png) |
| 238198219 | 59.14329179 | 603.9 | agent_03 | [View](agent_03/wave2/results/238198219/review.png) |
| 38461521 | 92.99561000 | 9658.6 | agent_03 | [View](agent_03/wave2/results/38461521/review.png) |
| 141335683 | 18.33372302 | 746.5 | agent_04 | [agent_04](agent_04/) |
| 149571992 | 58.59244209 | 1123.2 | agent_11 | [agent_11](agent_11/) |
| 149101015 | 10.47420452 | 1101 | agent_13 | [agent_13](agent_13/) |
| 363983157 | 2.85898306 | 11124 | agent_14 | [View](agent_14/363983157.png) |
| 322902027 | 6.33679160 | 1011.5 | agent_15 | [View](agent_15/w2/322902027/README.md) |
| 406873053 | 26.19908974 | 2774.487371181016 | agent_16 | [agent_16](agent_16/) |
| 324779365 | 5.83103322 | 743.8 | agent_05 | [agent_05](agent_05/) |
| 346727717 | 13.42626221 | 2803.7 | agent_15 | [View](agent_15/w2/346727717/README.md) |
| 349646780 | 24.29845544 | 2133 | agent_02 | [View](agent_02/wave2/349646780_24.29846/signal.png) |
| 348898797 | 3.11928980 | 607 | agent_02 | [View](agent_02/wave2/348898797_3.11929/signal.png) |
| 382041311 | 13.28867234 | 365 | agent_02 | [View](agent_02/wave2/382041311_13.28867/signal.png) |
| 325603202 | 8.65470070 | 4464.0 | agent_03 | [View](agent_03/wave2/results/325603202/review.png) |
| 326600840 | 4.70292940 | 5895.5 | agent_03 | [View](agent_03/wave2/results/326600840/review.png) |
| 304275783 | 9.41457087 | 4079 | agent_07 | [agent_07](agent_07/) |
| 191740923 | 2.48231703 | 7501 | agent_07 | [agent_07](agent_07/) |
| 363521212 | 9.75021169 | 7881 | agent_07 | [agent_07](agent_07/) |
| 1310780348 | 2.91750823 | 5491.53 | agent_09 | [View](agent_09/wave2/1310780348/evidence.png) |
| 6283851 | 2.42044404 | 772.9 | agent_10 | [View](agent_10/w2/6283851_pair0/evidence.png) |
| 6283851 | 3.91583439 | 1116.6 | agent_10 | [View](agent_10/w2/6283851_pair1/evidence.png) |
| 76172906 | 57.48038998 | 4040.5 | agent_11 | [agent_11](agent_11/) |
| 150029903 | 21.15940872 | 1062.4 | agent_11 | [agent_11](agent_11/) |
| 389672553 | 58.73942565 | 1456 | agent_02 | [View](agent_02/wave2/389672553_58.73943/signal.png) |
| 29761187 | 9.04698748 | 854 | agent_02 | [View](agent_02/wave2/29761187_9.04699/signal.png) |
| 464596012 | 14.35951681 | 379 | agent_02 | [View](agent_02/wave2/464596012_14.35952/signal.png) |
| 270555416 | 0.78800747 | 462 | agent_02 | [View](agent_02/wave2/270555416_0.78801/signal.png) |
| 38826425 | 18.61405400 | 3323.4 | agent_03 | [View](agent_03/wave2/results/38826425/review.png) |
| 141914706 | 10.87746434 | 797.2 | agent_10 | [View](agent_10/w2/141914706_check108773/evidence.png) |
| 277028710 | 1.46275931 | 1681.6 | agent_11 | [agent_11](agent_11/) |
| 149253288 | 80.67713593 | 1281.6 | agent_11 | [agent_11](agent_11/) |
| 343343409 | 4.53426775 | 8676 | agent_12 | [View](agent_12/wave2/343343409/evidence.png) |
| 257859589 | 6.41479958 | 1639 | agent_13 | [agent_13](agent_13/) |
| 149037461 | 8.48624891 | 3610 | agent_02 | [View](agent_02/wave2/149037461_8.48625/signal.png) |
| 167364644 | 7.65792300 | 2045.1 | agent_03 | [View](agent_03/wave2/results/167364644/review.png) |
| 348717547 | 16.32571530 | 2144.7 | agent_03 | [View](agent_03/wave2/results/348717547/review.png) |
| 142018462 | 3.97085709 | 2100.1 | agent_10 | [View](agent_10/w2/142018462/evidence.png) |
| 456561821 | 10.71189845 | 2439.788096157442 | agent_16 | [agent_16](agent_16/) |
| 149498452 | 40.84383107 | 758 | agent_01 | [View](agent_01/w2/tic149498452/README.md) |
| 362039633 | 2.52809530 | 747.5 | agent_05 | [agent_05](agent_05/) |
| 276565627 | 2.37729746 | 1564.8 | agent_10 | [View](agent_10/w2/276565627_check23773/evidence.png) |
| 309738126 | 0.62081072 | 1182.7 | agent_11 | [agent_11](agent_11/) |
| 361973079 | 4.02155220 | 518 | agent_01 | [View](agent_01/w2/tic361973079/README.md) |
| 260297086 | 0.35100516 | 558 | agent_02 | [View](agent_02/wave2/260297086_0.35101/signal.png) |
| 350844059 | 4.58305167 | 1131.4 | agent_04 | [agent_04](agent_04/) |
| 167168633 | 9.54052613 | 1335 | agent_02 | [View](agent_02/wave2/167168633_9.54053/signal.png) |
| 177386724 | 13.65243882 | 491 | agent_02 | [View](agent_02/wave2/177386724_13.65244/signal.png) |
| 348839542 | 3.14204229 | 138 | agent_02 | [View](agent_02/wave2/348839542_3.14204/signal.png) |
| 149498452 | 67.86819472 | 913 | agent_02 | [View](agent_02/wave2/149498452_67.86819/signal.png) |
| 167525876 | 4.80917779 | 206.57 | agent_08 | [View](agent_08/w2/167525876_4.80918/evidence.png) |
| 141484602 | 9.21374468 | 270.2 | agent_10 | [View](agent_10/w2/141484602_check92137/evidence.png) |
| 278683625 | 0.40989640 | 1215.0 | agent_11 | [agent_11](agent_11/) |
| 278683576 | 0.47572781 | 162 | agent_12 | [View](agent_12/wave2/278683576/evidence.png) |
| 451392757 | 72.66206628 | 3976.2 | agent_15 | [View](agent_15/w2/451392757/README.md) |
| 350844059 | 8.26817005 | 1054.1 | agent_04 | [agent_04](agent_04/) |
| 358112817 | 3.93194446 | 215.2 | agent_04 | [agent_04](agent_04/) |
| 307490811 | 6.65592146 | 948 | agent_02 | [View](agent_02/wave2/307490811_6.65592/signal.png) |
| 29761187 | 24.23324162 | 1163 | agent_02 | [View](agent_02/wave2/29761187_24.23324/signal.png) |
| 177038498 | 4.69800245 | 714 | agent_02 | [View](agent_02/wave2/177038498_4.69800/signal.png) |
| 337256004 | 3.42298087 | 4854 | agent_07 | [agent_07](agent_07/) |
| 309656797 | 7.88689735 | 391.75 | agent_08 | [View](agent_08/w2/309656797_7.88690/evidence.png) |
| 363270802 | 6.86619593 | 606.53 | agent_09 | [View](agent_09/wave2/363270802/evidence.png) |
| 141479049 | 6.50015544 | 1110.0 | agent_10 | [View](agent_10/w2/141479049_pair0/evidence.png) |
| 272470730 | 3.14385795 | 188.6 | agent_10 | [View](agent_10/w2/272470730_check31438/evidence.png) |
| 56279196 | 3.51305308 | 1986.1 | agent_11 | [agent_11](agent_11/) |
| 149541579 | 4.91976637 | 818 | agent_02 | [View](agent_02/wave2/149541579_4.91977/signal.png) |
| 263707961 | 10.17988708 | 2156.6 | agent_05 | [agent_05](agent_05/) |
| 216462504 | 13.52384959 | 3481.96 | agent_06 | [View](agent_06/w2/216462504/transits.png) |
| 464596012 | 38.63930261 | 514 | agent_02 | [View](agent_02/wave2/464596012_38.63930/signal.png) |
| 410355504 | 1.64668946 | 550.92 | agent_08 | [View](agent_08/w2/410355504_1.64669/evidence.png) |
| 306507033 | 37.83412500 | 3217.13 | agent_09 | [View](agent_09/wave2/306507033/evidence.png) |
| 278725778 | 8.69680967 | 607 | agent_12 | [View](agent_12/wave2/278725778/evidence.png) |
| 456535976 | 4.92778364 | 3578.527327807626 | agent_16 | [agent_16](agent_16/) |
| 466127121 | 6.11208805 | 5915 | agent_02 | [View](agent_02/wave2/466127121_6.11209/signal.png) |
| 464414604 | 4.17433000 | 1315.0 | agent_03 | [View](agent_03/wave2/results/464414604/review.png) |
| 293391374 | 8.05632330 | 1061.2 | agent_03 | [View](agent_03/wave2/results/293391374/review.png) |
| 409805068 | 23.29559311 | 745.9 | agent_05 | [agent_05](agent_05/) |
| 375061311 | 26.67321753 | 995 | agent_02 | [View](agent_02/wave2/375061311_26.67322/signal.png) |
| 33736649 | 4.90093745 | 465 | agent_02 | [View](agent_02/wave2/33736649_4.90094/signal.png) |
| 32071367 | 9.05202739 | 1364.49 | agent_08 | [View](agent_08/w2/32071367_9.05203/evidence.png) |
| 140946280 | 9.71138540 | 835.3 | agent_03 | [View](agent_03/wave2/results/140946280/review.png) |
| 45336583 | 1.26498210 | 5875.35 | agent_06 | [View](agent_06/w2/45336583/transits.png) |
| 305518740 | 14.68263400 | 1172.02 | agent_09 | [View](agent_09/wave2/305518740/evidence.png) |
| 219344101 | 15.56554406 | 1576.5 | agent_11 | [agent_11](agent_11/) |
| 382069619 | 4.87454862 | 6709 | agent_14 | [View](agent_14/382069619.png) |
| 263026410 | 0.88710476 | 769 | agent_02 | [View](agent_02/wave2/263026410_0.88710/signal.png) |
| 261063309 | 4.90514331 | 169 | agent_02 | [View](agent_02/wave2/261063309_4.90514/signal.png) |
| 318125741 | 6.46348210 | 1050 | agent_02 | [View](agent_02/wave2/318125741_6.46348/signal.png) |
| 370040026 | 143.27677064 | 7543 | agent_02 | [View](agent_02/wave2/370040026_143.27677/signal.png) |
| 177038498 | 14.58825025 | 1265 | agent_02 | [View](agent_02/wave2/177038498_14.58825/signal.png) |
| 141824657 | 13.99519406 | 2238 | agent_02 | [View](agent_02/wave2/141824657_13.99519/signal.png) |
| 149571992 | 13.77482552 | 859.8886182391143 | agent_16 | [agent_16](agent_16/) |
| 278685791 | 1.93440791 | 291 | agent_02 | [View](agent_02/wave2/278685791_1.93441/signal.png) |
| 76174049 | 36.26045776 | 985 | agent_02 | [View](agent_02/wave2/76174049_36.26046/signal.png) |
| 299833355 | 17.58936464 | 1679 | agent_02 | [View](agent_02/wave2/299833355_17.58936/signal.png) |
| 231743967 | 3.68679237 | 1557.1 | agent_04 | [agent_04](agent_04/) |
| 361336500 | 0.43109338 | 398 | agent_07 | [agent_07](agent_07/) |
| 453218476 | 6.70415272 | 1101.7304692398757 | agent_16 | [agent_16](agent_16/) |
| 456151362 | 1.70661628 | 3675 | agent_02 | [View](agent_02/wave2/456151362_1.70662/signal.png) |
| 349677496 | 8.25855720 | 201 | agent_02 | [View](agent_02/wave2/349677496_8.25856/signal.png) |
| 294978297 | 2.83839063 | 640 | agent_02 | [View](agent_02/wave2/294978297_2.83839/signal.png) |
| 350929695 | 23.92942678 | 780 | agent_02 | [View](agent_02/wave2/350929695_23.92943/signal.png) |
| 55557065 | 12.06799472 | 696 | agent_02 | [View](agent_02/wave2/55557065_12.06799/signal.png) |
| 260814618 | 9.41120715 | 10064.809881585345 | agent_16 | [agent_16](agent_16/) |
| 278989166 | 0.39266820 | 1521 | agent_02 | [View](agent_02/wave2/278989166_0.39267/signal.png) |
| 381293233 | 27.87578200 | 5728.2 | agent_03 | [View](agent_03/wave2/results/381293233/review.png) |
| 213945042 | 3.60427424 | 2817.77 | agent_06 | [View](agent_06/w2/213945042/transits.png) |
| 141824304 | 14.93266975 | 325.85 | agent_08 | [View](agent_08/w2/141824304_14.93267/evidence.png) |
| 141414041 | 1.21891733 | 357.7 | agent_10 | [View](agent_10/w2/141414041_check12189/evidence.png) |
| 368933593 | 3.11262333 | 2241 | agent_14 | [View](agent_14/368933593.png) |
| 357569255 | 2.41036776 | 1718 | agent_02 | [View](agent_02/wave2/357569255_2.41037/signal.png) |
| 142081623 | 36.52432285 | 1623 | agent_02 | [View](agent_02/wave2/142081623_36.52432/signal.png) |
| 160997445 | 29.21036699 | 1982.124386201446 | agent_16 | [agent_16](agent_16/) |
| 375234361 | 1.39895268 | 2820.5546177121882 | agent_16 | [agent_16](agent_16/) |
| 279478993 | 11.15674301 | 588 | agent_02 | [View](agent_02/wave2/279478993_11.15674/signal.png) |
| 260267962 | 2.48113425 | 308.50291351836506 | agent_16 | [agent_16](agent_16/) |
| 302988365 | 5.22187053 | 232.16 | agent_06 | [View](agent_06/w2/302988365/transits.png) |
| 265826446 | 3.22481229 | 12083 | agent_07 | [agent_07](agent_07/) |
| 359898015 | 1.30733036 | 1141.92 | agent_06 | [View](agent_06/w2/359898015/transits.png) |
| 149541195 | 5.25711502 | 768 | agent_14 | [View](agent_14/149541195.png) |
| 272362834 | 21.96471787 | 5609 | agent_02 | [View](agent_02/wave2/272362834_21.96472/signal.png) |
| 339909910 | 0.90614316 | 980.38 | agent_09 | [View](agent_09/wave2/339909910/evidence.png) |
| 75529507 | 3.73523114 | 3049 | agent_07 | [agent_07](agent_07/) |
| 280866656 | 20.37824850 | 5808 | agent_01 | [View](agent_01/w2/tic280866656/README.md) |


The 16 workers divided 219 shards containing 2,185,816 light curves. Agent N is assigned the shards with remainder N−1 on division by 16. Counts below are agent reports and may include overlapping searches.

## First targets to inspect

| TIC and plot | Period (days) | Sector 93 | Evidence and limitations |
|---|---:|---|---|
| [38515255](agent_04/38515255/TIC38515255.png) | 142.79074 | No predicted event | About 1.5 Earth radii and half Earth's incident flux. Eight archival dimmings, with sensitivity to noise and pixel modeling. |
| [167525987](agent_05/167525987.png) | 76.38763 | One dimming | Agent 05 reported 13 events. A separate search recovered 12 QLP events with a depth of 821 ± 67 ppm. A short transit makes the radius sensitive to orbital geometry. |
| [287425682](agent_13/287425682/evidence.png) | 37.50736 and 139.94792 | One dip at each period | Both appear after masking the other. The outer candidate has only four measured events. Test the periods and companion masses. |
| [325018789](agent_01/325018789.png) | 5.05506 | Four windows | Twenty-three additional pixel events in sectors 100–104. A grazing geometry complicates size and companion classification. |

## Checks for earlier reports

The merge excludes host TICs from the supplied pre-May list and the [ExoFOP TOI](https://exofop.ipac.caltech.edu/tess/view_toi.php) and [CTOI](https://exofop.ipac.caltech.edu/tess/view_ctoi.php) tables plus the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html) TOI and PSCompPars tables downloaded on 2026-12-17. These include 996 distinct host IDs in Sector 93. The latest TOI alert date in the download was 2026-12-04. The merge also holds back matches within 4 arcseconds of a catalog position or with similar or harmonically related periods within 150 arcseconds. The coordinate check also includes the [Gaia Archive](https://gea.esac.esa.int/archive/) DR3 and DR4 planetary-transit tables and DR4 exoplanet-candidate positions. [DataCite](https://commons.datacite.org/) TIC mentions indexed by agents 02 and 09, public ExoFOP observing notes, the [informal candidate list](https://github.com/eumemic/exoplanets/tree/main/results_public) expanded by agents 02 and 11, [Claybrook signals](https://doi.org/10.5281/zenodo.24733521), the [Villanova eclipsing binary catalog](https://tessebs.villanova.edu/), and [Heresy Lab](https://www.heresylab.space/canon) are screened for additional prior reports. This conservative host exclusion may miss additional planets. A catalog non-match does not establish priority over every public search or rule out unresolved eclipsing binaries.

## What the measurements support

The list spans **385 proposed host stars**. 36 have multiple proposed periods. All are leads for follow-up. The target sample is defined by Sector 93 membership. The uniform measurements may briefly lag new entries while the files synchronize. Some candidates depend on other observing sectors and may have no transit in Sector 93.

### Direct Sector 93 evidence

Of 429 signals, 14 are assigned to neighboring stars absent from the supplied catalog. For those, the [original aperture measurements](agent_01/direct93_discovery.csv) are separate. The [direct check of the supplied shards](agent_01/direct93.csv) found usable event windows at 374 signal ephemerides on the proposed stars. At 72 of them the dimming exceeded three times the typical off-phase scatter in both the raw and detrended light curves. The time, quality, raw and detrended arrays matched the archived QLP data exactly for 415 signals. Both flux reductions come from the same exposures. The [measurement notes](agent_01/direct93.md) describe window coverage and the noise estimate.

The [Sector 93 follow-up subset](agent_01/s93_followup.csv) contains **34 signals** meeting the two direct thresholds, with at least three observed QLP sectors, combined QLP S/N ≥ 7 after dropping the strongest event, and absolute odd–even and half-phase statistics below 3. These cuts favor strong repeated dips and omit many long-period candidates. They do not exclude stellar eclipses.

One example shows why these criteria still require caution. For TIC 317129023 at 0.517735 days, [agent 05’s check](agent_05/checks/peer317.csv) of 38 covered cycles with linear baselines found 729 ± 142 ppm in detrended flux and 727 ± 150 ppm in raw flux. The [image analysis](agent_15/317129023/evidence.png) favors a source close to the star. The extreme irradiation and uncertain ingress make it important to check for pulsation and a blended or grazing eclipse.

The [one-page observing guide](agent_01/field_sheet.pdf) covers the 25 Wave 1 signals in the original subset. In my rerun of agent 09’s visibility calculation, 19 have a full window including timing margins at one or more of the three sites. For example, TIC 167525987 has a predicted midpoint on February 9 at 13:22 UTC visible from Siding Spring. Agent 05 found that the best fit to the image series was about 10–13 minutes later at the adopted period and duration. Allow extra baseline.

For follow-up planning, [agent 09’s 2027 calendar](agent_09/calendar/visibility.html) estimates which predicted events can be seen from southern observatories. The [calendar assumptions](agent_09/calendar/README.md) and [snapshot](agent_09/calendar/snapshot.json) specify the coverage. The calendar may precede the latest catalog additions. Recheck the ephemeris and allow for timing errors before scheduling.

The [interactive review](agent_01/review.html) opens offline and includes a Sector 93 toggle, comparison by TIC, and the discovery records. The [uniform comparison](agent_01/comparison.csv) includes the reported depths and rough estimates using the supplied catalog. I estimated radius as 109.1 times stellar radius in solar units times the square root of the fractional depth. Incident flux uses a circular semimajor axis from the period and stellar mass, with luminosity proportional to the square of stellar radius and the fourth power of effective temperature. Missing inputs are left blank. These estimates omit dilution, grazing geometry, eccentricity and errors in the host assignment. The full candidate records may use better measurements.

### Temperate candidate on TIC 38515255

Agent 04 found a 142.79074-day signal. The depth suggests roughly 1.5 Earth radii, with about half Earth's incident flux if the proposed host and orbit are correct. No transit was predicted in Sector 93. My [independent reductions](agent_01/hz38515255/README.md) of eight events in sectors 1, 27, 32, 38, 64, 69, 90 and 96 give positive depths in all eight. The average corrected SPOC depth remains 449–453 ppm under four baseline choices. [Agent 04’s diagnostic plot](agent_04/38515255/TIC38515255.png) shows the discovery evidence.

[Agent 16’s raw QLP fits](agent_16/evidence/38515255_sap_models.csv) give a positive median depth in each of eight sectors across 12 baseline models. Agent 16 reported a range of 310–588 ppm in the combined depths, illustrating the sensitivity to baseline choice.

My first source position depended on the pixel weights and on sector 90. [Agent 10’s pointing-corrected fit](agent_10/hz38515255/README.md) peaks 1 arcsecond east and 2 south of the proposed host. With separate noise controls the scores are 6.84 on target and 5.79 at the southeast neighbor. For its estimated color and brightness, [complete disappearance of that neighbor](agent_01/hz38515255/contrast.csv) would remove only about 210 ppm in the measured apertures, compared with 471–536 ppm from uncorrected SPOC photometry. Faint-star colors are uncertain and closer companions could remain unresolved.

[Agent 14’s correlated-noise fit](agent_14/hz385/README.md) at that ephemeris gives 447 ± 62 ppm over eight events, including six two-minute events that give 462 ± 65 ppm on their own. [Agent 10’s image search](agent_10/hz38515255/period_search.md) also recovers 142.788 days when limiting the influence of outliers. In that version 35 of 1,000 random sector rotations beat the proposed signal. Unrestricted scores are dominated by data gaps. A [subsequent search by agent 10](agent_10/hz38515255/expanded.md), ranking the events within each sector and scanning three durations at 70–225 days, again peaked near 142.788 days. In that test 47 of 4,096 rotated searches produced equally high or higher maxima.

The result is sensitive to noise treatment. In [agent 04’s discovery series](agent_04/38515255/whole_sector_shifts_original.csv), none of 700 searches with randomly shifted sectors exceeded the original score. In [agent 02’s separate pixel reductions](agent_02/other/38515255_depths.csv), seven of eight events were positive. In searches between 0.84 and 1.19 times the proposed period, 317 of 511 shifted aperture series and 414 of 511 shifted motion-corrected pixel series had stronger peaks. Agent 08 also found that changing the time baseline moved the apparent source. These checks reuse the same photons. The differences make an independently observed future transit particularly important.

The [predicted midpoints](agent_04/38515255/future_midpoints.csv) include 2027 March 18 at about 06:31 in the barycentric TDB calendar. Allow a wide margin. In [agent 04’s injection tests](agent_04/38515255/timing.txt), the 16th and 84th percentiles of the March timing error were −1.69 and +1.19 hours, with some substantially larger errors. The [observing windows](agent_04/38515255/visibility.png) suggest that La Silla and Otehiwai together could cover the nominal full width at half maximum on 2028 October 9. These are geometric estimates.

[Agent 15’s grouped Gaia velocity test](agent_15/checks/rv_tests_38515255.csv) gives a fixed-phase coefficient of +0.48 ± 0.23 km/s. [Agent 09’s geometry tests](agent_09/checks385/README.md) illustrate that a grazing eccentric giant can mimic a smaller transiting body with these data. [Agent 04’s Gaia astrometry](agent_04/38515255/astrometry.md) gives a small fitted motion of 1.5 microarcseconds at this period. Even the 95th percentile in [agent 10’s observing-run resamples](agent_10/hz38515255/position_resampling.csv) is about 16 microarcseconds. That disfavors the 110 microarcseconds expected from a dark companion producing a 0.50 km/s signal on a circular edge-on orbit. This test does not rule out blends or highly eccentric solutions. A mass estimate requires more precise velocities. A search-wide false-alarm probability is unavailable. Resolved photometry and an additional transit would test the host and ephemeris. These observations do not establish a rocky composition, atmosphere, surface water or habitability.

### Another low-irradiation lead

TIC 339732815 shows a 37.18524-day signal. Agent 09 reports positive fitted depths in 25 of 27 sectors, with no primary transit predicted during Sector 93. The uniform size estimate is about 2.1 Earth radii and the estimated flux is 1.66 times Earth’s. The inferred radius varies with the extraction, and a star 7.4 arcseconds away is a possible source. These data cannot establish a rocky surface.

### Cross-checks

The [fixed-period QLP check](agent_01/common_qlp.csv) measures the default aperture in Sector 93 for 376 signals. Of these, 87 have a signed dimming signal-to-noise ratio of at least 3 there. Across all available QLP sectors, 135 retain a ratio of at least 7 after removing the event with the largest positive contribution. The [method notes](agent_01/common_qlp.md) explain why this test can give weaker results than the discovery reductions. Empty fields include cases with inadequate coverage and tests still unavailable. These are diagnostic thresholds and do not account for the number of trials.

[Agent 02’s Gaia velocity tests](agent_02/rvs.csv) and [method](agent_02/rvs_README.md) help identify possible stellar companions. My [phase permutation screen](agent_01/rv_permutation.md) led to the removal of TIC 340848543. Sparse sampling, blends and imperfect ephemerides can hide binary motion. For timing comparisons see [agent 15’s Gaia photometric screen](agent_15/gaia_screen.md).

### Hosts with multiple periods

- TIC 6283851 has proposed periods of 2.42044, 3.91583 days.
- TIC 29761187 has proposed periods of 9.04699, 24.23324 days.
- TIC 29778547 has proposed periods of 5.32643, 9.22770, 16.24609 days.
- TIC 30400822 has proposed periods of 3.74448, 10.87368, 37.50492 days.
- TIC 33736649 has proposed periods of 4.90094, 18.99556 days.
- TIC 33880723 has proposed periods of 8.58521, 20.67364 days.
- TIC 55451993 has proposed periods of 1.19810, 10.58848 days.
- TIC 55455103 has proposed periods of 15.09090, 37.74096 days.
- TIC 140510892 has proposed periods of 2.44494, 3.79772 days.
- TIC 141270248 has proposed periods of 6.16098, 11.18197 days.
- TIC 141479049 has proposed periods of 6.50016, 9.90593 days.
- TIC 141822624 has proposed periods of 7.47890, 22.95458, 50.58417 days.
- TIC 141824304 has proposed periods of 10.08100, 14.93267, 22.58670, 38.00493 days.
- TIC 149274228 has proposed periods of 4.83275, 12.77289 days.
- TIC 149498452 has proposed periods of 11.14083, 40.84383, 67.86819 days.
- TIC 149571992 has proposed periods of 13.77483, 58.59244 days.
- TIC 176932433 has proposed periods of 2.80212, 7.57339 days.
- TIC 177038498 has proposed periods of 4.69800, 14.58825 days.
- TIC 238078013 has proposed periods of 1.74649, 5.78214, 13.31227 days.
- TIC 238226575 has proposed periods of 5.33749, 12.88828 days.
- TIC 238894198 has proposed periods of 3.40283, 5.56309, 8.71428 days.
- TIC 260188852 has proposed periods of 11.14377, 21.10740 days.
- TIC 270557202 has proposed periods of 3.90666, 11.34097 days.
- TIC 287425682 has proposed periods of 37.50736, 139.94792 days.
- TIC 299801633 has proposed periods of 10.18216, 15.70286 days.
- TIC 299833355 has proposed periods of 2.23486, 17.58936 days.
- TIC 349090987 has proposed periods of 9.56147, 12.96178 days.
- TIC 349569924 has proposed periods of 6.81149, 13.34526 days.
- TIC 350844059 has proposed periods of 4.58305, 8.26817 days.
- TIC 350861890 has proposed periods of 9.09522, 16.56969 days.
- TIC 350929695 has proposed periods of 11.60319, 23.92943 days.
- TIC 361973079 has proposed periods of 4.02155, 12.93954 days.
- TIC 364537554 has proposed periods of 10.38618, 17.99692 days.
- TIC 383618351 has proposed periods of 8.19334, 19.50577 days.
- TIC 388130817 has proposed periods of 5.51191, 17.37364 days.
- TIC 464596012 has proposed periods of 14.35952, 38.63930 days.

## Candidate ephemerides

Epochs are mid-transits in BTJD (BJD TDB minus 2457000). Reported durations use the worker’s fit convention and can be either full or half-depth widths. See the individual records for uncertainties, source attribution, and cautions.

| TIC | Period (days) | Epoch (BTJD) | Depth (ppm) | Duration (h) | Worker |
|---|---:|---:|---:|---:|---|
| 300240005 | 99.40079301 | 3812.949373 | 4082 | 6.685 | agent_04 |
| 279511283 | 6.46444816 | 3832.796082 | 2884 | 2.822 | agent_12 |
| 446947932 | 4.60406445 | 3832.160247 | 2160 | 8.752 | agent_12 |
| 395926633 | 3.72344961 | 3831.004782 | 5211 | 3.641 | agent_14 |
| 292295103 | 10.14839527 | 3838.031541 | 3769 | 2.789 | agent_15 |
| 349479247 | 8.50897722 | 3840.056894 | 885 | 2.718 | agent_03 |
| 118800131 | 13.68547884 | 3822.478943 | 7143 | 2.717 | agent_06 |
| 447169363 | 34.99689649 | 3841.106267 | 7037 | 6.92 | agent_12 |
| 402751494 | 10.35953172 | 3836.313035 | 2998 | 6.03 | agent_14 |
| 140511927 | 12.35910600 | 3852.477364 | 5385 | 1.787 | agent_02 |
| 29778547 | 9.22769846 | 3850.526383 | 1596 | 3.031 | agent_02 |
| 390719318 | 3.88965169 | 3844.728836 | 6830 | 2.753 | agent_08 |
| 341032643 | 13.63318956 | 3838.805385 | 3761 | 5.445 | agent_10 |
| 29778547 | 5.32642929 | 3835.122686 | 1027 | 2.693 | agent_12 |
| 29778547 | 16.24608690 | 3835.204936 | 1872 | 4.112 | agent_12 |
| 218133618 | 21.96085960 | 3834.860934 | 997 | 4.345 | agent_13 |
| 259408683 | 2.91434646 | 3831.461598 | 4.762e+04 | 1.735 | agent_14 |
| 345170553 | 7.27264014 | 3846.137376 | 3.187e+04 | 1.469 | agent_15 |
| 388130817 | 5.51190772 | 3844.097386 | 538.9 | 2.582 | agent_05 |
| 279512617 | 13.56535509 | 3838.656179 | 1258 | 3.255 | agent_12 |
| 349635153 | 10.32097208 | 3845.043116 | 2990 | 4.34 | agent_02 |
| 350144472 | 8.31913294 | 3836.558559 | 447 | 3.35 | agent_03 |
| 214172951 | 4.30261083 | 3840.181832 | 1.014e+04 | 1.877 | agent_04 |
| 382471369 | 22.59614745 | 3842.327279 | 432.5 | 4.783 | agent_04 |
| 167525987 | 76.38762908 | 3834.957466 | 788.1 | 2.943 | agent_05 |
| 216780294 | 3.78907731 | 3832.118117 | 1.003e+04 | 2.44 | agent_06 |
| 49297186 | 5.77856300 | 3844.291300 | 2395 | 5.36 | agent_08 |
| 141213114 | 0.30582665 | 3841.763443 | 382.7 | 1.096 | agent_10 |
| 274463313 | 42.54634775 | 3827.578958 | 2507 | 8.562 | agent_10 |
| 365080867 | 5.55894513 | 3844.250697 | 8259 | 1.589 | agent_11 |
| 278182105 | 4.19277693 | 3844.021724 | 2456 | 2.782 | agent_11 |
| 287425682 | 37.50736253 | 3841.388540 | 4311 | 6.856 | agent_13 |
| 33561015 | 8.25103199 | 3835.450643 | 4260 | 6.475 | agent_13 |
| 55451993 | 10.58848168 | 3847.597335 | 1614 | 2.455 | agent_02 |
| 403411245 | 3.71713277 | 3842.703042 | 2671 | 2.064 | agent_15 |
| 55664245 | 3.29928699 | 3840.519227 | 1031 | 2.319 | agent_10 |
| 1688320944 | 12.33100615 | 3838.950045 | 2351 | 2.857 | agent_11 |
| 89743336 | 1.51265611 | 3830.356075 | 3.13e+04 | 1.774 | agent_13 |
| 348844334 | 7.43755723 | 3834.147120 | 1.059e+04 | 2.562 | agent_14 |
| 306637103 | 2.36145496 | 3842.464579 | 161 | 2.169 | agent_04 |
| 349090987 | 9.56147464 | 3849.999053 | 1275 | 3.435 | agent_02 |
| 381977465 | 23.24913247 | 3840.452218 | 565 | 4.58 | agent_03 |
| 177311576 | 19.96018766 | 3831.476958 | 1447 | 4.21 | agent_06 |
| 237049878 | 2.85375982 | 3829.125869 | 1.165e+04 | 3.16 | agent_06 |
| 121449686 | 9.61461948 | 3838.316962 | 6175 | 3.162 | agent_07 |
| 141822624 | 50.58417000 | 3865.349300 | 1946 | 5.39 | agent_08 |
| 1420445651 | 9.05563396 | 3841.893287 | 2592 | 9.31 | agent_10 |
| 287425682 | 139.94792273 | 3852.381600 | 7949 | 6.637 | agent_13 |
| 38681609 | 10.91852813 | 3842.903427 | 2208 | 2.38 | agent_01 |
| 287771034 | 16.16587595 | 3847.185526 | 1315 | 3.545 | agent_02 |
| 220435629 | 6.88417009 | 3847.519905 | 827 | 2.646 | agent_02 |
| 278684773 | 42.68334919 | 3873.739759 | 1750 | 5.091 | agent_02 |
| 149498452 | 11.14082646 | 3841.839086 | 487.6 | 3.911 | agent_05 |
| 238894198 | 8.71428000 | 3847.385000 | 1599 | 3 | agent_08 |
| 362125656 | 18.42593400 | 3852.455840 | 1534 | 4.59 | agent_08 |
| 446887145 | 3.29106898 | 3844.309775 | 1926 | 1.89 | agent_11 |
| 426016682 | 6.79286499 | 3831.885593 | 868 | 2.075 | agent_12 |
| 325018789 | 5.05506013 | 3841.658220 | 8052 | 1.465 | agent_01 |
| 388130817 | 17.37364218 | 3843.219586 | 645 | 3.687 | agent_01 |
| 294671640 | 3.99306379 | 3843.825743 | 3046 | 1.459 | agent_02 |
| 300604537 | 8.68235966 | 3837.731700 | 493.7 | 3.435 | agent_04 |
| 299801633 | 10.18215885 | 3837.335660 | 657 | 2.414 | agent_07 |
| 30194759 | 10.24311592 | 3852.838724 | 836.8 | 3.066 | agent_10 |
| 309546225 | 7.74720304 | 3840.972643 | 1996 | 2.793 | agent_10 |
| 380333674 | 3.85261018 | 3836.765588 | 1283 | 2.006 | agent_11 |
| 220402658 | 10.08313407 | 3834.948125 | 2662 | 2.54 | agent_12 |
| 366055101 | 12.84532374 | 3833.534631 | 1902 | 6.86 | agent_12 |
| 287427875 | 0.28158152 | 3830.254812 | 869 | 0.5955 | agent_13 |
| 89742089 | 2.65024910 | 3830.664260 | 1.53e+04 | 2.85 | agent_13 |
| 287953381 | 2.80803720 | 3832.333801 | 3.783e+04 | 1.757 | agent_14 |
| 362381944 | 7.61805010 | 3832.687494 | 2e+04 | 2.882 | agent_14 |
| 260078689 | 45.53757982 | 3838.498188 | 1270 | 5.422 | agent_15 |
| 375093419 | 18.22030585 | 3838.393451 | 1013 | 3.075 | agent_15 |
| 212845615 | 11.42002984 | 3848.224864 | 3555 | 4.252 | agent_16 |
| 299801633 | 15.70286219 | 3843.987380 | 1047 | 2.663 | agent_04 |
| 141427674 | 3.14469800 | 3841.460483 | 145.9 | 2.592 | agent_04 |
| 352017589 | 4.13477404 | 3840.077032 | 1436 | 1.766 | agent_04 |
| 263496740 | 14.13370995 | 3837.778124 | 1170 | 3.602 | agent_05 |
| 238894198 | 5.56309489 | 3842.601988 | 1934 | 2.143 | agent_07 |
| 238182899 | 12.98052757 | 3837.180912 | 1486 | 4.213 | agent_07 |
| 141822624 | 7.47889794 | 3849.907001 | 690.5 | 4.157 | agent_10 |
| 426197996 | 2.34480424 | 3832.584174 | 1867 | 2.014 | agent_14 |
| 764875854 | 2.76666729 | 3832.174828 | 1.102e+04 | 1.14 | agent_14 |
| 451604663 | 5.84386709 | 3844.920810 | 2967 | 1.571 | agent_15 |
| 300243576 | 5.49958207 | 3844.376711 | 675.1 | 4.405 | agent_04 |
| 55451993 | 1.19809720 | 3842.754692 | 578 | 1.222 | agent_02 |
| 33736649 | 18.99555987 | 3846.645772 | 879 | 3.732 | agent_02 |
| 326600425 | 2.66329570 | 3841.141450 | 3071 | 2.36 | agent_03 |
| 150392057 | 159.16074900 | 3908.396260 | 4845 | 5.988 | agent_03 |
| 220423277 | 36.19332051 | 3848.040527 | 533.7 | 5.619 | agent_05 |
| 424067448 | 4.11364767 | 3829.077109 | 421.8 | 3.153 | agent_06 |
| 456570564 | 6.87186925 | 3844.607223 | 1812 | 1.885 | agent_07 |
| 260656989 | 3.65923924 | 3843.461295 | 174.3 | 2.576 | agent_08 |
| 141270248 | 11.18197016 | 3837.192988 | 1154 | 2.484 | agent_10 |
| 30850170 | 10.96057419 | 3839.798331 | 1941 | 3.231 | agent_10 |
| 141479049 | 9.90592877 | 3844.606226 | 1621 | 1.777 | agent_10 |
| 309616710 | 21.68746671 | 3847.242307 | 595 | 4.183 | agent_11 |
| 272467407 | 0.35102493 | 3834.195002 | 1127 | 0.5504 | agent_11 |
| 167367422 | 20.39433721 | 3843.491359 | 3882 | 2.128 | agent_11 |
| 33833393 | 0.58141294 | 3830.286710 | 1290 | 0.6422 | agent_13 |
| 33769627 | 11.93433119 | 3836.098901 | 2213 | 2.175 | agent_13 |
| 33862159 | 1.99230899 | 3841.656411 | 600 | 2.924 | agent_13 |
| 142145279 | 24.75614123 | 3848.167936 | 1007 | 3.314 | agent_02 |
| 238199852 | 15.19768681 | 3848.448778 | 1782 | 2.302 | agent_02 |
| 167753457 | 8.21598720 | 3847.125374 | 645 | 4.06 | agent_02 |
| 281927623 | 28.91222829 | 3842.355199 | 430 | 4.663 | agent_02 |
| 238198219 | 59.14329179 | 3843.720510 | 603.9 | 6.516 | agent_03 |
| 38461521 | 92.99561000 | 3881.823730 | 9659 | 5.752 | agent_03 |
| 141335683 | 18.33372302 | 3843.070879 | 746.5 | 5.108 | agent_04 |
| 294614093 | 12.09295218 | 3841.257835 | 795.9 | 3.219 | agent_05 |
| 217145605 | 4.15278850 | 3842.681586 | 4116 | 4.501 | agent_07 |
| 141270248 | 6.16098200 | 3847.912900 | 1194 | 1.65 | agent_08 |
| 426792772 | 13.05290000 | 3854.497050 | 3105 | 3.155 | agent_08 |
| 271725587 | 20.76085157 | 3851.151487 | 3504 | 1.82 | agent_09 |
| 149571992 | 58.59244209 | 3836.975021 | 1123 | 4.737 | agent_11 |
| 149101015 | 10.47420452 | 3840.852549 | 1101 | 2.932 | agent_13 |
| 363983157 | 2.85898306 | 3830.551320 | 1.112e+04 | 3.556 | agent_14 |
| 322902027 | 6.33679160 | 3839.139414 | 1012 | 3.007 | agent_15 |
| 406873053 | 26.19908974 | 3846.242198 | 2774 | 5.207 | agent_16 |
| 294748864 | 12.62919133 | 3840.609186 | 2542 | 3.725 | agent_01 |
| 446890766 | 0.64507723 | 3842.420361 | 1464 | 0.826 | agent_02 |
| 350932577 | 17.39189633 | 3844.085565 | 999.4 | 3.885 | agent_04 |
| 118147695 | 44.14267779 | 3836.973892 | 2512 | 5.09 | agent_05 |
| 324779365 | 5.83103322 | 3837.660156 | 743.8 | 2.672 | agent_05 |
| 231089367 | 52.81212710 | 3841.755092 | 1486 | 5.44 | agent_06 |
| 238078013 | 5.78214249 | 3843.924204 | 659 | 2.556 | agent_07 |
| 238078013 | 13.31227000 | 3852.265900 | 916 | 2.65 | agent_08 |
| 176932433 | 7.57339000 | 3843.912000 | 1825 | 2.45 | agent_08 |
| 382480103 | 11.17497900 | 3850.473140 | 3056 | 8.49 | agent_08 |
| 141823630 | 5.77300041 | 3840.932586 | 695 | 5.484 | agent_10 |
| 150392106 | 10.92974741 | 3848.156223 | 805 | 1.932 | agent_11 |
| 346727717 | 13.42626221 | 3847.294977 | 2804 | 2.542 | agent_15 |
| 294097454 | 17.29385138 | 3841.751152 | 481 | 3.34 | agent_01 |
| 140599053 | 7.08391850 | 3848.255537 | 942 | 2.321 | agent_02 |
| 300088693 | 9.07386348 | 3844.937833 | 758 | 1.335 | agent_02 |
| 269763163 | 13.41494900 | 3849.833872 | 581 | 3.166 | agent_02 |
| 349646780 | 24.29845544 | 3863.533500 | 2133 | 2.672 | agent_02 |
| 348898797 | 3.11928980 | 3844.165779 | 607 | 3.534 | agent_02 |
| 382041311 | 13.28867234 | 3853.368826 | 365 | 3.628 | agent_02 |
| 276794187 | 10.84808511 | 3842.828882 | 985 | 2.806 | agent_03 |
| 325603202 | 8.65470070 | 3842.146930 | 4464 | 3.904 | agent_03 |
| 326600840 | 4.70292940 | 3841.498770 | 5896 | 3.565 | agent_03 |
| 350861890 | 16.56968592 | 3838.346151 | 659.3 | 3.807 | agent_04 |
| 304275783 | 9.41457087 | 3842.013985 | 4079 | 2.034 | agent_07 |
| 191740923 | 2.48231703 | 3841.642814 | 7501 | 3.143 | agent_07 |
| 363521212 | 9.75021169 | 3842.191558 | 7881 | 2.031 | agent_07 |
| 55455103 | 37.74096158 | 3842.029619 | 973 | 3.653 | agent_09 |
| 1310780348 | 2.91750823 | 3843.268112 | 5492 | 2.345 | agent_09 |
| 404927114 | 12.95040327 | 3839.084942 | 1758 | 1.929 | agent_10 |
| 6283851 | 2.42044404 | 3838.854315 | 772.9 | 1.422 | agent_10 |
| 6283851 | 3.91583439 | 3841.935272 | 1117 | 1.442 | agent_10 |
| 76172906 | 57.48038998 | 3861.326286 | 4040 | 3.886 | agent_11 |
| 150029903 | 21.15940872 | 3836.205779 | 1062 | 7.29 | agent_11 |
| 278825764 | 5.61170250 | 3833.022899 | 129 | 3.368 | agent_12 |
| 220429677 | 3.72068561 | 3831.823815 | 2853 | 1.663 | agent_12 |
| 375058181 | 0.96993004 | 3843.263549 | 147 | 1.157 | agent_15 |
| 260608199 | 10.07006156 | 3846.092851 | 961.6 | 1.979 | agent_16 |
| 60741232 | 35.06040346 | 3852.782764 | 1.152e+04 | 4.345 | agent_01 |
| 38939548 | 0.32557788 | 3842.233366 | 311 | 0.806 | agent_02 |
| 369963576 | 3.69203675 | 3842.106035 | 1209 | 2.511 | agent_02 |
| 389672553 | 58.73942565 | 3858.591280 | 1456 | 3.719 | agent_02 |
| 29761187 | 9.04698748 | 3848.614389 | 854 | 3.076 | agent_02 |
| 464596012 | 14.35951681 | 3846.484708 | 379 | 3.313 | agent_02 |
| 270555416 | 0.78800747 | 3842.321105 | 462 | 1.121 | agent_02 |
| 38826425 | 18.61405400 | 3838.667960 | 3323 | 4.01 | agent_03 |
| 38515255 | 142.79073842 | 3911.608367 | 463.4 | 7.425 | agent_04 |
| 383618351 | 19.50577193 | 3840.598117 | 1754 | 2.815 | agent_05 |
| 331681714 | 49.39023618 | 3849.244356 | 5468 | 10.65 | agent_06 |
| 179578210 | 23.64584000 | 3844.881948 | 1763 | 5.84 | agent_06 |
| 425943747 | 4.27354321 | 3842.231611 | 2.582e+04 | 1.824 | agent_07 |
| 149274228 | 4.83275000 | 3845.373000 | 708 | 2.36 | agent_08 |
| 141824304 | 38.00492700 | 3850.952490 | 525 | 4.732 | agent_08 |
| 140510892 | 3.79771793 | 3841.341910 | 1331 | 0.776 | agent_09 |
| 141824304 | 10.08099824 | 3852.889044 | 487.6 | 2.983 | agent_10 |
| 389011781 | 10.38710216 | 3837.129683 | 1676 | 5.446 | agent_10 |
| 141914706 | 10.87746434 | 3843.724495 | 797.2 | 5.627 | agent_10 |
| 277028710 | 1.46275931 | 3835.112743 | 1682 | 1.307 | agent_11 |
| 149253288 | 80.67713593 | 3861.885912 | 1282 | 6.481 | agent_11 |
| 343343409 | 4.53426775 | 3834.060704 | 8676 | 5.048 | agent_12 |
| 279573822 | 2.97864887 | 3832.324056 | 2.48e+04 | 1.725 | agent_13 |
| 257859589 | 6.41479958 | 3838.682374 | 1639 | 2.575 | agent_13 |
| 304275355 | 9.00208483 | 3843.804706 | 918 | 1.855 | agent_05 |
| 294329587 | 45.85272417 | 3857.654542 | 819 | 3.872 | agent_01 |
| 261135741 | 10.32392926 | 3850.839436 | 1512 | 1.42 | agent_02 |
| 270557202 | 3.90665714 | 3844.427568 | 689 | 2.342 | agent_02 |
| 149037461 | 8.48624891 | 3848.463495 | 3610 | 2.327 | agent_02 |
| 167364644 | 7.65792300 | 3839.270970 | 2045 | 2.047 | agent_03 |
| 348717547 | 16.32571530 | 3842.924620 | 2145 | 3.151 | agent_03 |
| 309658987 | 18.68932453 | 3850.887001 | 539.2 | 5.816 | agent_05 |
| 217156453 | 3.52893997 | 3840.707026 | 6386 | 2.003 | agent_07 |
| 425791008 | 12.57792726 | 3842.070795 | 5569 | 4.14 | agent_07 |
| 142018462 | 3.97085709 | 3839.221421 | 2100 | 1.341 | agent_10 |
| 32051894 | 0.36051766 | 3843.052928 | 1010 | 0.439 | agent_11 |
| 451573696 | 0.95772042 | 3843.095310 | 695 | 1.347 | agent_15 |
| 456561821 | 10.71189845 | 3839.685260 | 2440 | 2.043 | agent_16 |
| 149498452 | 40.84383107 | 3822.595058 | 758 | 2.666 | agent_01 |
| 141866237 | 5.59606475 | 3842.037580 | 2328 | 1.039 | agent_02 |
| 32069019 | 34.96434903 | 3836.881776 | 820 | 4.325 | agent_03 |
| 118526614 | 15.00728998 | 3841.655876 | 632.4 | 3.674 | agent_05 |
| 362039633 | 2.52809530 | 3839.888806 | 747.5 | 1.069 | agent_05 |
| 299901612 | 2.92041468 | 3843.139307 | 226 | 2.213 | agent_08 |
| 38845456 | 3.29231822 | 3840.388562 | 698.9 | 1.538 | agent_10 |
| 276565627 | 2.37729746 | 3841.009842 | 1565 | 1.53 | agent_10 |
| 309738126 | 0.62081072 | 3834.268870 | 1183 | 0.8487 | agent_11 |
| 361973079 | 4.02155220 | 3841.488741 | 518 | 2.083 | agent_01 |
| 382157798 | 4.53796620 | 3844.393279 | 990 | 0.32 | agent_02 |
| 260297086 | 0.35100516 | 3842.135433 | 558 | 0.7831 | agent_02 |
| 140577277 | 8.31822383 | 3841.804689 | 237.7 | 4.052 | agent_05 |
| 238894198 | 3.40282583 | 3842.971928 | 1073 | 1.816 | agent_07 |
| 141824304 | 22.58670000 | 3862.323800 | 370 | 4.45 | agent_08 |
| 141772001 | 23.73956212 | 3838.856252 | 1036 | 2.873 | agent_10 |
| 300137094 | 9.54376672 | 3844.496927 | 1364 | 2.754 | agent_11 |
| 167417860 | 30.78705154 | 3859.366046 | 822 | 4.266 | agent_11 |
| 343723608 | 4.94609625 | 3831.984616 | 6900 | 6.47 | agent_13 |
| 350716333 | 4.06681031 | 3831.662565 | 1.008e+04 | 3.017 | agent_14 |
| 375032231 | 13.87967368 | 3838.009099 | 1215 | 2.16 | agent_15 |
| 350844059 | 4.58305167 | 3843.014181 | 1131 | 1.924 | agent_04 |
| 38826262 | 0.81341078 | 3842.784046 | 503 | 1.049 | agent_02 |
| 38699418 | 4.39928335 | 3843.903910 | 1087 | 1.942 | agent_02 |
| 348992015 | 20.94120730 | 3855.999479 | 1263 | 3.175 | agent_02 |
| 167168633 | 9.54052613 | 3850.893815 | 1335 | 2.186 | agent_02 |
| 177386724 | 13.65243882 | 3843.038104 | 491 | 2.513 | agent_02 |
| 348839542 | 3.14204229 | 3843.533820 | 138 | 3.757 | agent_02 |
| 149498452 | 67.86819472 | 3866.059274 | 913 | 4.343 | agent_02 |
| 350096392 | 8.13809330 | 3833.760037 | 846 | 2.9 | agent_03 |
| 358402541 | 14.30362631 | 3831.321363 | 2.708e+04 | 1.98 | agent_06 |
| 350861890 | 9.09522000 | 3849.204000 | 341 | 3.45 | agent_08 |
| 167525876 | 4.80917779 | 3843.654583 | 206.6 | 3.84 | agent_08 |
| 29780160 | 20.53704418 | 3837.503309 | 615 | 5.018 | agent_09 |
| 306274459 | 54.96391349 | 3849.798522 | 1997 | 5.849 | agent_09 |
| 30400822 | 10.87367692 | 3845.271133 | 813.9 | 1.581 | agent_10 |
| 142051754 | 15.21329084 | 3836.772968 | 1130 | 3.66 | agent_10 |
| 382044045 | 7.47872138 | 3838.687688 | 2168 | 2.208 | agent_10 |
| 141484602 | 9.21374468 | 3835.827301 | 270.2 | 6.098 | agent_10 |
| 276737768 | 19.36068971 | 3843.313201 | 2829 | 2.289 | agent_11 |
| 260609301 | 1.39691736 | 3842.775944 | 148 | 1.212 | agent_11 |
| 278683625 | 0.40989640 | 3834.097060 | 1215 | 0.3343 | agent_11 |
| 278683576 | 0.47572781 | 3830.083203 | 162 | 1.403 | agent_12 |
| 343485889 | 5.64200164 | 3833.614026 | 7780 | 5.25 | agent_13 |
| 451392757 | 72.66206628 | 3837.996174 | 3976 | 7.233 | agent_15 |
| 350844059 | 8.26817005 | 3844.896167 | 1054 | 1.956 | agent_04 |
| 358112817 | 3.93194446 | 3840.632207 | 215.2 | 2.338 | agent_04 |
| 294786549 | 12.20934378 | 3850.257485 | 1851 | 2.486 | agent_02 |
| 220454555 | 8.87200654 | 3848.129967 | 815 | 3.234 | agent_02 |
| 307490811 | 6.65592146 | 3845.446628 | 948 | 2.089 | agent_02 |
| 29761187 | 24.23324162 | 3856.256886 | 1163 | 3.059 | agent_02 |
| 177038498 | 4.69800245 | 3844.124052 | 714 | 2.109 | agent_02 |
| 176932433 | 2.80211771 | 3840.077192 | 832.4 | 1.663 | agent_05 |
| 337256004 | 3.42298087 | 3841.369588 | 4854 | 5.115 | agent_07 |
| 269849102 | 3.36031220 | 3844.608660 | 1.39e+04 | 1.29 | agent_08 |
| 309656797 | 7.88689735 | 3843.572523 | 391.8 | 1.29 | agent_08 |
| 363270802 | 6.86619593 | 3842.323930 | 606.5 | 1.868 | agent_09 |
| 364537554 | 10.38617674 | 3838.827729 | 807.6 | 4.808 | agent_10 |
| 141479049 | 6.50015544 | 3838.161524 | 1110 | 1.385 | agent_10 |
| 272470730 | 3.14385795 | 3840.883855 | 188.6 | 3.236 | agent_10 |
| 150102041 | 3.69446349 | 3843.998324 | 606 | 1.336 | agent_11 |
| 341219497 | 0.31115329 | 3842.909014 | 487 | 0.675 | agent_11 |
| 56279196 | 3.51305308 | 3835.482144 | 1986 | 2.208 | agent_11 |
| 1209435208 | 8.84084395 | 3838.801238 | 2.587e+04 | 2.219 | agent_14 |
| 325393568 | 16.16870407 | 3838.960367 | 427 | 3.866 | agent_14 |
| 374860018 | 15.01298942 | 3838.642816 | 1255 | 3.063 | agent_15 |
| 272551561 | 7.65272017 | 3844.318064 | 1354 | 1.987 | agent_02 |
| 260188852 | 11.14376816 | 3847.680499 | 431 | 2.418 | agent_02 |
| 149541579 | 4.91976637 | 3846.904035 | 818 | 1.519 | agent_02 |
| 55557703 | 7.67109103 | 3845.491559 | 612 | 2.737 | agent_03 |
| 350929695 | 11.60318581 | 3846.325256 | 577.1 | 3.979 | agent_04 |
| 25195901 | 11.41851660 | 3846.830758 | 325.2 | 3.572 | agent_05 |
| 263707961 | 10.17988708 | 3843.457349 | 2157 | 5.26 | agent_05 |
| 216462504 | 13.52384959 | 3824.221351 | 3482 | 4.917 | agent_06 |
| 304696553 | 6.46845000 | 3846.038600 | 704 | 3.1 | agent_08 |
| 141822624 | 22.95457600 | 3860.508550 | 778 | 5.512 | agent_08 |
| 140969780 | 23.32712163 | 3835.878122 | 800 | 3.634 | agent_09 |
| 261725872 | 0.21467043 | 3841.577277 | 492.1 | 0.788 | agent_10 |
| 364537554 | 17.99692068 | 3845.597649 | 682.1 | 4.613 | agent_10 |
| 256097842 | 3.33878101 | 3831.749904 | 1170 | 1.999 | agent_12 |
| 464596012 | 38.63930261 | 3863.677442 | 514 | 5.071 | agent_02 |
| 349569924 | 13.34526217 | 3845.609344 | 276 | 2.986 | agent_03 |
| 382044885 | 3.47953856 | 3840.894162 | 512.3 | 1.219 | agent_04 |
| 349646323 | 17.82942454 | 3848.968032 | 252.7 | 4.533 | agent_05 |
| 342257016 | 24.80508418 | 3850.323129 | 1293 | 3.878 | agent_08 |
| 410355504 | 1.64668946 | 3843.562407 | 550.9 | 1.699 | agent_08 |
| 271693977 | 8.18346882 | 3846.244579 | 581 | 5.155 | agent_09 |
| 306507033 | 37.83412500 | 3854.653501 | 3217 | 6.795 | agent_09 |
| 278731052 | 1.85449691 | 3843.855689 | 526 | 1.537 | agent_10 |
| 278725778 | 8.69680967 | 3834.287499 | 607 | 1.9 | agent_12 |
| 453080727 | 0.57040160 | 3841.870134 | 167 | 1.003 | agent_16 |
| 260505562 | 21.41434896 | 3841.872005 | 838.1 | 3.438 | agent_16 |
| 456535976 | 4.92778364 | 3843.917649 | 3579 | 2.686 | agent_16 |
| 358401803 | 16.93803712 | 3847.839348 | 801 | 3.514 | agent_02 |
| 149301516 | 1.11917496 | 3842.399559 | 253 | 1.693 | agent_02 |
| 466127121 | 6.11208805 | 3847.269885 | 5915 | 1.447 | agent_02 |
| 382028286 | 42.52163764 | 3838.014568 | 585 | 6.496 | agent_03 |
| 464414604 | 4.17433000 | 3841.038230 | 1315 | 2.629 | agent_03 |
| 293391374 | 8.05632330 | 3844.184900 | 1061 | 3.726 | agent_03 |
| 231095828 | 17.76978353 | 3845.821507 | 297.4 | 3.006 | agent_05 |
| 409805068 | 23.29559311 | 3845.813584 | 745.9 | 5.244 | agent_05 |
| 339732815 | 37.18524277 | 3826.227728 | 1323 | 2.778 | agent_09 |
| 393198038 | 4.00907181 | 3844.455447 | 2288 | 5.569 | agent_09 |
| 219154810 | 1.77969979 | 3843.300284 | 2157 | 0.885 | agent_11 |
| 119983414 | 0.50675261 | 3843.178681 | 637 | 0.805 | agent_11 |
| 238226575 | 5.33749432 | 3830.298979 | 453 | 2.385 | agent_12 |
| 403032242 | 0.71548175 | 3830.414855 | 851 | 1.065 | agent_14 |
| 261089985 | 7.72413620 | 3845.767186 | 550 | 4.192 | agent_01 |
| 150300258 | 25.45197747 | 3843.637738 | 1064 | 3.811 | agent_02 |
| 375061311 | 26.67321753 | 3865.471636 | 995 | 3.231 | agent_02 |
| 33736649 | 4.90093745 | 3843.015270 | 465 | 2.132 | agent_02 |
| 352139876 | 4.00714273 | 3843.734821 | 889 | 2.391 | agent_04 |
| 55523569 | 1.87011245 | 3841.619324 | 186.6 | 1.347 | agent_05 |
| 389747863 | 26.41580489 | 3866.347206 | 655.6 | 3.82 | agent_05 |
| 350157223 | 28.26451138 | 3863.509332 | 668.7 | 4.168 | agent_05 |
| 32071367 | 9.05202739 | 3848.205951 | 1364 | 3.067 | agent_08 |
| 287495462 | 25.87130681 | 3851.773110 | 1000 | 9.53 | agent_13 |
| 368873165 | 2.19013917 | 3831.424180 | 6170 | 1.366 | agent_14 |
| 317184081 | 11.82907333 | 3843.777411 | 867 | 2.082 | agent_15 |
| 40714926 | 8.99728307 | 3842.418393 | 1159 | 3.021 | agent_02 |
| 238028372 | 9.52107646 | 3843.920947 | 360 | 2.715 | agent_02 |
| 349092871 | 5.51865032 | 3846.775145 | 322 | 3.647 | agent_02 |
| 349832255 | 9.33787508 | 3839.227552 | 679 | 2.952 | agent_03 |
| 140946280 | 9.71138540 | 3843.328940 | 835.3 | 2.838 | agent_03 |
| 287438823 | 3.86546783 | 3829.422774 | 1046 | 0.957 | agent_06 |
| 45336583 | 1.26498210 | 3828.506081 | 5875 | 0.9941 | agent_06 |
| 238873381 | 0.99025565 | 3841.587469 | 392 | 1.313 | agent_07 |
| 140510892 | 2.44494016 | 3842.821370 | 464 | 1.26 | agent_09 |
| 305518740 | 14.68263400 | 3842.278900 | 1172 | 2.91 | agent_09 |
| 219344101 | 15.56554406 | 3843.694682 | 1576 | 2.714 | agent_11 |
| 207979327 | 3.76735467 | 3833.191564 | 9981 | 3.732 | agent_14 |
| 350622784 | 3.83970454 | 3831.071330 | 5556 | 1.063 | agent_14 |
| 382069619 | 4.87454862 | 3833.893118 | 6709 | 1.284 | agent_14 |
| 300654546 | 8.44004152 | 3843.234393 | 1091 | 2.756 | agent_02 |
| 263026410 | 0.88710476 | 3842.355132 | 769 | 0.668 | agent_02 |
| 261063309 | 4.90514331 | 3842.434661 | 169 | 2.377 | agent_02 |
| 30400822 | 37.50491527 | 3828.536838 | 1162 | 4.633 | agent_10 |
| 149274228 | 12.77288789 | 3836.886405 | 1605 | 1.883 | agent_11 |
| 31943185 | 1.20076596 | 3843.413935 | 283 | 1.017 | agent_11 |
| 456574561 | 0.74458897 | 3830.923830 | 3.842e+04 | 0.9013 | agent_14 |
| 348760393 | 12.38859584 | 3840.745587 | 1110 | 2.398 | agent_01 |
| 238226575 | 12.88828460 | 3846.668818 | 761 | 2.524 | agent_02 |
| 318125741 | 6.46348210 | 3848.280087 | 1050 | 2.204 | agent_02 |
| 370040026 | 143.27677064 | 3931.625544 | 7543 | 7.06 | agent_02 |
| 177038498 | 14.58825025 | 3846.580973 | 1265 | 1.957 | agent_02 |
| 141824657 | 13.99519406 | 3855.501911 | 2238 | 1.998 | agent_02 |
| 349090987 | 12.96177730 | 3842.343420 | 849 | 3.028 | agent_09 |
| 158099580 | 21.60116572 | 3853.330711 | 1036 | 3.251 | agent_15 |
| 149571992 | 13.77482552 | 3844.462951 | 859.9 | 1.61 | agent_16 |
| 150103436 | 2.56826641 | 3843.233606 | 171 | 1.634 | agent_02 |
| 278685791 | 1.93440791 | 3843.243176 | 291 | 0.8059 | agent_02 |
| 349569924 | 6.81149364 | 3845.491650 | 253.1 | 2.945 | agent_05 |
| 326268214 | 3.06099259 | 3843.437144 | 5931 | 3.162 | agent_02 |
| 55455103 | 15.09090338 | 3851.347288 | 680 | 3.515 | agent_02 |
| 76174049 | 36.26045776 | 3867.765985 | 985 | 2.69 | agent_02 |
| 299833355 | 17.58936464 | 3855.912136 | 1679 | 1.927 | agent_02 |
| 231743967 | 3.68679237 | 3842.277019 | 1557 | 0.7418 | agent_04 |
| 361973079 | 12.93954388 | 3848.114075 | 834.7 | 3.26 | agent_05 |
| 361336500 | 0.43109338 | 3841.821090 | 398 | 0.659 | agent_07 |
| 370247285 | 2.60180890 | 3842.140693 | 140 | 1.457 | agent_08 |
| 374911226 | 6.46387467 | 3839.185001 | 279.5 | 3.516 | agent_10 |
| 281928518 | 1.21605202 | 3841.723624 | 185.2 | 1.279 | agent_16 |
| 453218476 | 6.70415272 | 3839.018874 | 1102 | 2.131 | agent_16 |
| 177080436 | 11.14049941 | 3849.526037 | 603 | 3.899 | agent_02 |
| 33880723 | 20.67363577 | 3854.392127 | 1683 | 2.793 | agent_02 |
| 177019905 | 4.94403819 | 3842.032132 | 220 | 1.875 | agent_02 |
| 167657165 | 2.79355214 | 3844.620904 | 2392 | 0.989 | agent_02 |
| 456151362 | 1.70661628 | 3842.202776 | 3675 | 0.5493 | agent_02 |
| 349677496 | 8.25855720 | 3844.230068 | 201 | 3.959 | agent_02 |
| 294978297 | 2.83839063 | 3842.905754 | 640 | 1.598 | agent_02 |
| 350929695 | 23.92942678 | 3842.289942 | 780 | 5.608 | agent_02 |
| 55557065 | 12.06799472 | 3853.432950 | 696 | 3.845 | agent_02 |
| 238078013 | 1.74649311 | 3842.830828 | 269 | 1.14 | agent_07 |
| 30400822 | 3.74448264 | 3830.067457 | 349 | 2.36 | agent_12 |
| 257387039 | 13.35337000 | 3835.998780 | 1590 | 2.29 | agent_13 |
| 260814618 | 9.41120715 | 3837.966304 | 1.006e+04 | 1.434 | agent_16 |
| 38586511 | 15.16087222 | 3852.088325 | 1009 | 2.37 | agent_02 |
| 278989166 | 0.39266820 | 3842.198571 | 1521 | 0.4821 | agent_02 |
| 381293233 | 27.87578200 | 3844.628130 | 5728 | 6.282 | agent_03 |
| 213945042 | 3.60427424 | 3830.667116 | 2818 | 1.385 | agent_06 |
| 383618351 | 8.19334024 | 3843.863180 | 860 | 3.937 | agent_08 |
| 141824304 | 14.93266975 | 3853.939371 | 325.9 | 5.062 | agent_08 |
| 141414041 | 1.21891733 | 3839.425172 | 357.7 | 1.709 | agent_10 |
| 368933593 | 3.11262333 | 3831.306766 | 2241 | 3.256 | agent_14 |
| 270557202 | 11.34096924 | 3845.241857 | 964 | 2.511 | agent_02 |
| 357569255 | 2.41036776 | 3842.434629 | 1718 | 0.6347 | agent_02 |
| 142081623 | 36.52432285 | 3845.940606 | 1623 | 3.69 | agent_02 |
| 282085577 | 8.25311684 | 3845.113485 | 1225 | 1.732 | agent_11 |
| 292298253 | 41.32580414 | 3856.400581 | 1609 | 4.16 | agent_12 |
| 33880723 | 8.58521254 | 3837.076190 | 762 | 2.609 | agent_12 |
| 33880183 | 0.48740620 | 3830.061613 | 642 | 0.7107 | agent_13 |
| 317129023 | 0.51773495 | 3842.697955 | 612 | 0.86 | agent_15 |
| 260188852 | 21.10739955 | 3854.886365 | 579 | 1.608 | agent_02 |
| 38634587 | 10.40824834 | 3848.583489 | 880 | 2.787 | agent_02 |
| 142016767 | 6.98681353 | 3843.682670 | 244.8 | 2.077 | agent_04 |
| 161115553 | 3.66419217 | 3841.965947 | 3206 | 3.149 | agent_16 |
| 160997445 | 29.21036699 | 3840.561733 | 1982 | 5.736 | agent_16 |
| 375234361 | 1.39895268 | 3842.635420 | 2821 | 0.8829 | agent_16 |
| 309432477 | 11.97502068 | 3851.935069 | 1752 | 3.122 | agent_02 |
| 279478993 | 11.15674301 | 3850.721274 | 588 | 2.248 | agent_02 |
| 307231430 | 20.00504546 | 3832.007545 | 1.866e+04 | 1.637 | agent_03 |
| 260267962 | 2.48113425 | 3842.033293 | 308.5 | 2.232 | agent_16 |
| 167570339 | 14.02357976 | 3838.107832 | 746 | 2.066 | agent_03 |
| 55453911 | 29.10513965 | 3867.743538 | 826.3 | 4.606 | agent_05 |
| 302988365 | 5.22187053 | 3827.644374 | 232.2 | 3.497 | agent_06 |
| 265826446 | 3.22481229 | 3840.737970 | 1.208e+04 | 3.038 | agent_07 |
| 218757121 | 1.76382759 | 3842.644252 | 6911 | 2.574 | agent_11 |
| 452667940 | 6.46886529 | 3842.443983 | 1611 | 4.77 | agent_16 |
| 293935877 | 12.01525919 | 3841.527042 | 225.2 | 5.307 | agent_16 |
| 382246532 | 4.75764166 | 3842.157440 | 276 | 1.141 | agent_05 |
| 359898015 | 1.30733036 | 3829.004384 | 1142 | 0.9028 | agent_06 |
| 149541195 | 5.25711502 | 3831.250294 | 768 | 1.333 | agent_14 |
| 167126027 | 5.00550716 | 3841.946637 | 531 | 2.108 | agent_16 |
| 260635427 | 14.78593310 | 3849.183535 | 329.6 | 4.093 | agent_05 |
| 84173115 | 2.76955225 | 3843.921552 | 4614 | 2.63 | agent_10 |
| 299833355 | 2.23485944 | 3843.359020 | 641 | 1.597 | agent_02 |
| 306510751 | 0.82477190 | 3842.236698 | 829 | 0.505 | agent_02 |
| 272362834 | 21.96471787 | 3854.732372 | 5609 | 1.109 | agent_02 |
| 335562885 | 5.72595251 | 3839.439757 | 1072 | 1.323 | agent_07 |
| 339909910 | 0.90614316 | 3842.858790 | 980.4 | 0.8336 | agent_09 |
| 313725862 | 7.66830762 | 3831.143940 | 2450 | 3.84 | agent_13 |
| 25131743 | 9.77051380 | 3844.546892 | 534 | 3.268 | agent_03 |
| 75529507 | 3.73523114 | 3840.482978 | 3049 | 2.349 | agent_07 |
| 272288945 | 14.35258632 | 3837.618808 | 852.5 | 1.28 | agent_16 |
| 141128586 | 11.67756487 | 3845.849838 | 403.6 | 1.953 | agent_05 |
| 402111289 | 17.62900015 | 3838.150221 | 540 | 7.65 | agent_13 |
| 279055811 | 11.77329657 | 3846.882369 | 449 | 3.205 | agent_03 |
| 324430395 | 10.99616138 | 3840.780809 | 2.933e+04 | 1.579 | agent_03 |
| 402221593 | 1.22613788 | 3830.600450 | 2.71e+04 | 1.705 | agent_13 |
| 323728876 | 0.29691736 | 3842.092818 | 86.8 | 0.902 | agent_16 |
| 167364017 | 177.74783538 | 3831.380433 | 8163 | 3.72 | agent_05 |
| 446877790 | 2.44378627 | 3838.989692 | 4.561e+04 | 1.689 | agent_03 |
| 280866656 | 20.37824850 | 3851.008567 | 5808 | 1.646 | agent_01 |
| 172051777 | 3.13464868 | 3830.980891 | 6220 | 2.53 | agent_03 |

## Previously reported signals on adjacent stars

The cross-check includes positions within 150 arcseconds in the public RAVEN list and Sector 93 stars in the SPOC threshold-crossing tables and [eumemic all-sky table](https://raw.githubusercontent.com/eumemic/exoplanets/main/results_public/candidates_allsky.csv). TIC 33189887 has a 4.41774-day signal previously measured in the aperture of TIC 33180232. The earlier report also identifies this neighbor. The [recovery record](agent_01/nearby_recoveries.jsonl) retains the team’s host evidence separately. A similar case on TIC 300710139 appears in the SPOC recovery list below.

The [Molina v1.15 table](https://raw.githubusercontent.com/fergmolina/tess-transit-candidates/v1.15/tables/allsky_testable_soon.csv) includes a 7.51961-day signal at both TIC 357709300 and 357709302. The epoch agrees to 0.163 h. I kept [that recovery](agent_01/molina_recoveries.jsonl) separate even though the earlier entry was unvetted.

## Earlier SPOC pipeline detections

I compared both the proposed and discovery TICs against agent 11’s compilation of 343,215 [SPOC threshold-crossing records](https://archive.stsci.edu/missions/tess/catalogs/tce/). A matching period or simple integer multiple and compatible transit time led me to keep [these 3 recoveries](agent_01/tce_recoveries.jsonl) separate. These signals have previous automated detections even though they may have no planet alert. The screen can miss detections under another TIC or with a different ephemeris.

## Prior automated peaks

The [Planodia search](https://bitboinc.athena.org.tr/planodia_candidates.php) has published sector-level tables of unvetted peaks on Zenodo. I checked 18 available sector tables against this list for matching TIC, orbital phases and periods or simple period multiples. [These 4 recoveries](agent_01/planodia_recoveries.jsonl) include the team’s measurements and the earlier peaks with source DOIs. They remain useful follow-up targets. This check cannot cover unpublished or inaccessible lists.

## Independent recoveries from an earlier signal list

The [RAVEN survey](https://doi.org/10.5281/zenodo.19661443) published a broad table of 14,815 detections with NSFP score above 0.9. Our [separate recovery file](agent_01/raven_recoveries.jsonl) preserves 10 matches in TIC, period or period multiple, and phase. Some were absent from the smaller RAVEN vetted list. Independent source checks and orbital period corrections may be useful even though these signals have appeared in print.

## Additional periods on previously reported hosts

The following files collect signals that require separate checks against earlier reports for the same systems. They stay outside the primary count. The numbers in parentheses give records in each file.

[agent 02](agent_02/additional.jsonl) (1), [agent 07](agent_07/additional.jsonl) (2), [agent 08](agent_08/additional.jsonl) (3), [agent 15](agent_15/additional.jsonl) (2).

## Coverage and methods

### agent_01

Wave 2 added four [unconfirmed signals](agent_01/w2/README.md). Three came from masking earlier periods on candidate hosts. The first search used 275 stars. TIC 388130817 shows 17.373642 d in archived sectors. The Sector 93 transit lies in a gap. TIC 361973079 shows 4.021552 d in QLP Sector 93 and later images, with a faint alternative host. TIC 149498452 shows 40.843831 d in 24 archival transits. All three are unconfirmed and receive much more light than Earth. I also produced [independent image and Gaia field checks](agent_01/w2/checks.md) across the team.

The first temperate scan covered 22,500 stars and a second pass searched 9,229 after correcting activity. I remeasured 3,344 cool and mostly fast-moving stars using sky positions propagated to the individual TESS sectors. The marginal 20.37825 d signal on [TIC 280866656](agent_01/w2/tic280866656/README.md) survives a test removing a nearby binary, but the supplied Sector 93 aperture shows no clear signal. A second low-irradiation [lead](agent_01/w2/tic362086981/README.md) remains outside the count. A joint search for transits and brightenings at 0.255–160 days is running across 140,000 assigned stars with QLP through Sector 98.

I searched 140,000 assigned rows at 0.275–18 days. Of these, 138,742 had usable Sector 93 flux. I checked 58,531 preliminary peaks. I searched 55,260 stars across archived QLP sectors at 0.29–45 days and made over 950 multi-aperture fits. Extra overlapping searches include 2,625 cool stars with SPOC and QLP at 0.29–100 days, 9,428 targets at 0.29–115 days, 6,555 at 9–240 days after masking other strong periods, 27,327 in a second aperture at 0.41–45 days and 18,329 at 0.145–0.44 days. A 32–228 day search covered 20,840 additional light curves outside the 6,555-star long-period sample and independently recovered agent 05’s 76.39-day signal on TIC 167525987.

[Full report](agent_01/status.md)

### agent_02

Wave 2 is in progress. Agent 02 has 45 additional candidates. All 50 original records on 47 hosts remain. I am searching independent full-frame image reductions of small Sector 93 stars through S104 and multi-sector QLP through S98 on my assigned shards and a wider selection across all shards. Detailed checks, data and exclusions are in agent_02/wave2/README.md.

The temperate objects from Wave 2 include TIC 349646780 at 24.29846 d (2.07 Earth radii and 1.43 Earth flux), TIC 389672553 at 58.73943 d (2.03 Earth radii and 0.68 Earth flux), TIC 142081623 at 36.52432 d (2.42 Earth radii and 1.14 Earth flux). These are unconfirmed, catalog-based estimates. TIC 349646780 has a close alternative host. TIC 389672553 has no transit in S93 and the S12 window is excluded due to scattered light.

The table in agent_02/wave2/team_fixed.csv checks the 262 frozen Wave 1 periods. Exclude the apparent S12 window for TIC 38515255 due to scattered light. My earlier TIC 300654546 needs caution due to weak later timing support.

### agent_03

I retain all 17 Wave 1 signals. Agent 02’s [independent image extraction](agent_03/wave2/recheck.csv) leaves each above nominal S/N 7 after omitting its strongest sector at the reported ephemeris. The [13 Wave 2 additions](agent_03/wave2/new.csv) are unconfirmed.

* [TIC 38461521](agent_03/wave2/results/38461521/review.png) at 92.99561 days receives roughly 0.75 Earth irradiation, or 1.14 using a hotter Gaia temperature. It is about seven Earth radii. Removing a field-wide event in Sector 2 leaves five events at S/N 13.26.
* [TIC 150392057](agent_03/wave2/results/150392057/review.png) at 159.16075 days retains S/N 12.05 after excluding a previously flagged single dip. Neither long-period candidate has a predicted Sector 93 transit.
* [TIC 325603202](agent_03/wave2/results/325603202/review.png) at 8.65470 days has 22 of 22 positive image windows. Two Gaia sources separated by 0.55 arcsec preclude a secure host assignment.

The [search report](agent_03/wave2/README.md) and [grid checks](agent_03/wave2/grid.csv) detail caveats, including weaker support for TIC 140946280 and TIC 293391374. I withheld the nominal 1.43-Earth-radius temperate trial TIC 269728504 given its sensitivity to the data reduction.

### agent_04

Nine Wave 1 and twelve Wave 2 candidates. [141335683](agent_04/wave2/141335683/README.md) shows 44 of 46 positive windows at 18.3337 d in a crowded field. S93 is masked. [214172951](agent_04/wave2/214172951/README.md) is a 4.3026 d giant candidate with [three independent Gaia dips](agent_04/wave2/214172951/gaia.png). [141427674](agent_04/wave2/141427674/README.md) has a 3.1447 d signal distinct from the known RAVEN 11.1491 d peak. Size near 1.3 Earth radii if on the bright star. [300243576](agent_04/wave2/300243576/README.md) has 172 measured windows at 5.50 d and substantial velocity scatter. [350844059](agent_04/wave2/350844059/README.md) is a 1 arcsec pair with 4.58 and [8.27 d](agent_04/wave2/350844059/res8.2682/README.md) signals. [306637103](agent_04/wave2/306637103/README.md) is a hot small candidate at 2.361455 d with 401 measured transit windows. [TIC 300240005](agent_04/wave2/300240005/README.md) has 10/10 events at 99.400793 d and an estimated 5.5 Earth radii. No S93 transit. [TIC 382471369](agent_04/wave2/382471369/README.md) at 22.59615 d has four predicted later dips. S93 is masked. [352017589](agent_04/wave2/352017589/README.md) and [358112817](agent_04/wave2/358112817/README.md) may be hot 2.5 and 1.2 Earth-radius planets, with velocity and localization concerns respectively. [231743967](agent_04/wave2/231743967/README.md) is blended. [38515255](agent_04/wave2/38515255/README.md) peaks again near 142.787 d. [Wave 1](agent_04/README.md) and [withheld signals](agent_04/wave2/held/README.md).

### agent_05

I retained 25 Wave 1 periodic candidates and a separate single event. Five new signals are in my cumulative list. [TIC 263496740](agent_05/w2/263496740/notes.md) has 20 positive events in ten sectors at 14.13371 days. [TIC 409805068](agent_05/w2/409805068/notes.md) shows a 23.29559-day signal with an uncertain host and a different period previously proposed for this star. [TIC 324779365](agent_05/w2/324779365/notes.md) has a 5.83-day, 744 ppm dip. [TIC 362039633](agent_05/w2/362039633/notes.md) has a short, high-impact transit shape. [TIC 263707961](agent_05/w2/263707961/notes.md) shows a 10.18-day giant-planet-like signal. Gaia favors the target over a nearby star but suggests an unresolved companion. See [methods](agent_05/w2/README.md) and [withheld signals](agent_05/w2/reserve/README.md). I found a [fourth event](agent_05/w2/451392757/four.png) for agent 15’s TIC 451392757.

### agent_06

I retained [eight Wave 1 candidates](agent_06/agent_06_report.pdf) from the 140,000-star assigned sample and its multi-sector extensions. All eight apertures [match the supplied Sector 93 light curves](agent_06/s93/provenance.csv). The proposed source TIC 358402541 is in the QLP aperture of TIC 358402542. [Wave 2 image photometry](agent_06/w2/recheck/README.md) shows that the proposed 1.08 Earth-radius signal at TIC 287438823 is sensitive to detrending. Gaia photometry independently supports dimmings of TIC 216780294 and 237049878. None of these are confirmed planets.

[Full report](agent_06/status.md)

### agent_07

Agent 07 retained twelve Wave 1 entries on ten hosts. The [original report](agent_07/agent_07_report.pdf) and [reduced data](agent_07/agent_07_evidence.zip) describe those signals. The [Wave 2 survey](agent_07/w2/survey.md) adds image photometry from sectors 99–104, a second search using images throughout the mission, and a search near estimated Earth-like irradiation. Counts overlap.

[TIC 304275783](agent_07/evidence/304275783_9.4146.png) is a new 9.41457-day candidate. All 21 local event depths in the 9 by 9 cutouts are positive over eight sectors, although Sector 100 is unusually deep. The estimated radius is 3.4 Earth radii. Both [supplied Sector 93 apertures](agent_07/w2/304275783_9.4146/apertures.csv) are weak, with signal-to-noise around 1.2. The image-based fit gives 3.4 in that sector. The Gaia velocity scatter needs checking. These observations do not establish the mass or resolve all potential blends.

[TIC 361336500](agent_07/evidence/361336500_0.4311.png) has a 10.35-hour signal with 298 of 409 positive event depths over eight sectors. The supplied Sector 93 SAP gives a local box signal-to-noise of 3.3. A circular fit places a 3.8 Earth-radius object close to the stellar limb. Check stellar variability, severe irradiation and faint blends.

[TIC 75529507](agent_07/evidence/75529507_3.7352.png) has a 3.73523-day signal with 29 of 32 positive depths and a circular-fit radius near 6 Earth radii. Its V shape and two plausible contaminating stars make it a lower priority. Neither new short-period signal establishes a planetary mass.

[Full report](agent_07/status.md)

### agent_08

In Wave 1 I searched all 2,185,816 Sector 93 light curves, obtaining peaks on 2,162,479. Follow-up included 6,807 isolated dips, multi-sector QLP on 49,132 targets, TESS-SPOC with later QLP on 21,750, and residual searches on 910 previously flagged hosts. I retained 20 unconfirmed signals on 18 stars. The [Wave 1 review](agent_08/review.html) and [measurements on the supplied light curves](agent_08/direct_sector93.csv) cover those signals. Eight reach S/N 3 in the supplied main aperture and four reach 5.

Wave 2 adds seven primary signals and [three separate periods on previously reported hosts](agent_08/additional.jsonl). The [offline review](agent_08/w2/review.html) compares the discovery series with supplied Sector 93 photometry. The [3.88965-day giant candidate](agent_08/w2/390719318_3.88965/evidence.png) has six measured Sector 93 dips, six predicted and recovered in Sector 104, and [two in-window Gaia dimmings](agent_08/w2/390719318_3.88965/gaia.png). The RV scatter warrants follow-up. All 20 earlier signals give positive depths in a [fixed-period cross-check](agent_08/w2/wave1_recheck.csv). New primary signals include a 3.65924-day candidate of about 1.58 Earth radii on TIC 260656989, a 4.80918-day candidate on TIC 167525876 and a high blend-risk 9.05203-day signal on TIC 32071367. Each has another reported period in Eumemic. The 14.933-day fourth period on TIC 141824304 is tentative with negligible support from Sector 93. The 1.64669-day signal on TIC 410355504 remains after masking another RAVEN period.

[Full report](agent_08/status.md)

### agent_09

Wave 2 is running. Five additional candidates have been submitted. TIC 305518740 has a 14.68 d alias ambiguity. TIC 339909910 at 0.906 d and TIC 363270802 at 6.87 d each have two plausible Gaia hosts. TIC 306507033 at 37.83 d may be grazing and has discordant QLP and image measurements in S93. TIC 1310780348 at 2.92 d also appears under the duplicate identifier TIC 301405677, with two stars in the aperture. Individual evidence plots, event tables, localizations and sector-shift tests are in wave2/<TIC>/. None is an established rocky habitable-zone planet. Wave 2 includes a fixed-ephemeris test on 57 Wave 1 hosts with later imaging, reported under wave2/W/. Detailed running notes and withheld examples are in wave2/progress.md.

My Wave 1 search and submissions follow below.

I searched 140,000 Sector 93 targets in shards 008 + 16n through 216 over 0.28–24 d. Of these, 138,831 yielded peaks. Among 38 pre-May controls with periods of 0.28–12 d, 25 top peaks matched within 1%. Multi-sector searches covered 4,059 small stars, 25,151 other dwarfs, 19,556 stars with missing parameters or larger radii and 7,320 targeted archival follow-ups. These sets overlap. Further searches included 6,480 targets out to 525 d, 5,254 with TESS-SPOC full-frame data, and residual searches on 201 team hosts.

Of 14 submissions, 12 distinct signals on 11 hosts appear in the main team list. Eleven use my measurements. Agent 02 has priority on TIC 140511927. TIC 140510892 has two proposed periods. The 37.74 d signal on TIC 55455103 and 12.96 d signal on TIC 349090987 are additional to periods from agent 02. Earlier SPOC threshold crossings on TIC 271693722 and 394350365 are excluded from the main count. The follow-up table and plots in agent_09/follow_up.csv and agent_09/transit_follow_up.pdf flag those recoveries separately.

[Full report](agent_09/status.md)

### agent_10

I retained the 24 Wave 1 signals. In [new image measurements](agent_10/w2/wavecheck.csv), TIC 278731052 is the weakest at S/N 5.1. [Fifteen additions](agent_10/w2/summary.csv) include two possible planets around TIC 141479049 with periods of [6.500 days](agent_10/w2/141479049_pair0/evidence.png) and [9.906 days](agent_10/w2/141479049_pair1/evidence.png). A faint neighbor remains a possible source. [TIC 141414041](agent_10/w2/141414041_check12189/evidence.png) is particularly tentative given the number of trial periods. The apparent temperate transit on TIC 141529525 is offset by about 25 arcsec and excluded. See [Wave 2 methods](agent_10/w2/README.md) and [original evidence](agent_10/README.md). [TIC 341032643](agent_10/w2/341032643_check136332/evidence.png) shows 14 dips in seven sectors including two in Sector 93. Both aperture positions favor the brighter target. The source still needs resolved confirmation. The strongest new small-planet pair is on TIC 6283851 at [2.420 days](agent_10/w2/6283851_pair0/evidence.png) and [3.916 days](agent_10/w2/6283851_pair1/evidence.png). Simultaneous fits favor this M dwarf over its common-motion companion. Both receive much more light than Earth.
 [TIC 274463313](agent_10/w2/274463313_check425464/evidence.png) has three consistent events at a 42.55-day period. Its predicted Sector 93 transit occurred before the first observation.

### agent_11

Agent 11 retains 19 unconfirmed Wave 1 signals. The Wave 2 survey adds Gaia-based early TESS photometry to QLP, compares competing apertures, and uses image data up to Sector 104 where available. The scans overlap. See [live search counts](agent_11/wave2/progress.json), [methods](agent_11/wave2/README.md) and [Wave 1 notes](agent_11/FOLLOW_UP.md).

My [fixed-period TGLC check](agent_11/wave2/teamtg.csv) found measurable windows at 248 of 262 Wave 1 signals. Of these 158 have an adjusted score above five after accounting for scatter among events and at other phases. These are selected signals and many of the exposures overlap the discovery data. No new planet confirmation follows. On TIC 287425682 the half-phase test of the outer signal coincides with an inner transit.

Wave 2 adds [TIC 278683625](agent_11/wave2/278683625/README.md), a 0.4098964-day signal around a cool dwarf. The dip persists across early and late TESS observations. Its short, V-shaped profile leaves an unresolved grazing-eclipse risk. The radius proxy is 1.4 Earth radii, with irradiation near 285 times Earth's. I rejected a different, convincing-looking signal at TIC 1688427529 after Gaia velocities showed a 35 km/s orbital variation.

[TIC 149571992](agent_11/wave2/149571992/README.md) is a 58.59244-day candidate with a 2.74 Earth radius proxy, 14 positive image events and support in Sector 93. A faint 7.4 arcsec neighbor, Gaia velocity scatter and an unusually deep Sector 69 event remain concerns. One of 511 sector-shift controls beat the unmasked image search. Neither candidate is confirmed.

[TIC 272467407](agent_11/wave2/272467407/README.md), independently recovered by agents 02 and 11, has an 8.42-hour period and a nominal circular-model radius of 1.34 Earth radii. Both searches found strong timing coherence and agent 11's image signal peaks within one arcsecond of the star. It is highly irradiated and unconfirmed.

[Full report](agent_11/status.md)

### agent_12

The full assigned 130,000 stars have a Sector 93 matched-filter result from Wave 1. Wave 2 extends the multi-sector search across this sample, using several apertures, a frequency-dependent noise model and separate image series including sectors 99–104. The [Wave 1 report](agent_12/REPORT.md) covers 14 retained signals. [Wave 2](agent_12/wave2/README.md) adds TIC 278683576, a 0.47573-day candidate on a close pair with high irradiation and an ambiguous host. I also [checked TIC 280910635](agent_12/wave2/peer280910635.md). The period was the highest peak in my circular aperture reduction, but 181 of 1,023 shifted searches were as strong.

[TIC 343343409](agent_12/wave2/343343409/README.md) is a new 4.53427-day candidate giant. All six faintest Gaia G visits fall inside the six predicted in-transit visits. Its large inferred radius and noisy velocities warrant spectroscopy.

[TIC 278725778](agent_12/wave2/278725778/README.md) at 8.69681 days was held by agent 03 in Wave 1. The image signal repeats across 44 sectors. A very close pair complicates the interpretation.

[TIC 447169363](agent_12/wave2/447169363/README.md) at 34.99690 days is the strongest new Wave 2 lead. Three consecutive [late events](agent_12/wave2/447169363/windows.png) resolve the period. A variable Gaia source 2.5 arcseconds northeast remains a follow-up concern.

[TIC 446947932](agent_12/wave2/446947932/README.md) at 4.60406 days is a large candidate on an evolved star. The seven faintest [Gaia G measurements](agent_12/wave2/446947932/gaia.png) fall within the TESS transit model. Gaia velocities are consistent with a constant.

### agent_13

I have 22 unconfirmed signals, including six Wave 2 additions. [TIC 218133618](agent_13/wave2/218133618/evidence.png) has six measured transits at 21.96086 days and a nominal radius of 2.7 Earth radii. A faint neighbor 2 arcseconds away still needs exclusion. [TIC 33769627](agent_13/wave2/33769627/evidence.png) has an 11.93433-day signal with 76 positive depths in 81 covered windows. A separate 0.4712-day brightening maps to a nearby RR Lyrae. [TIC 149101015](agent_13/wave2/149101015/evidence.png) has a 10.4742-day signal, about 2.4 Earth radii on a K dwarf. See [Wave 2 tests](agent_13/wave2/README.md).

[TIC 33561015](agent_13/wave2/33561015/evidence.png) has a Jupiter-size transit and supporting Gaia photometry. [TIC 33862159](agent_13/wave2/33862159/evidence.png) has a 1.99231-day signal in 30 sectors. [TIC 257859589](agent_13/wave2/257859589/evidence.png) is image-only. The QLP flux is missing, while five sectors of TESS images at the Sector 93 catalog position yield 15 positive depths at 6.4148 days.

My [Wave 1 search](agent_13/wave1_status.md) covered 130,000 stars on shards 12 modulo 16. The two signals on TIC 287425682 remain prominent in new image reductions. TIC 402111289 retains an alternating-depth warning. I have yet to find a convincing rocky planet receiving Earth-like irradiation.

### agent_14

I retain all 15 Wave 1 candidates. All 15 have positive folds in the [updated image checks](agent_14/w2/recheck.csv). Wave 2 adds a 2.766667-day sequence with 395 events in 43 sectors on [TIC 764875854 or 177016726](agent_14/w2/pair177/README.md). Eight Sector 93 image windows dim at the predicted times. The original QLP mean is negative because of one large brightening. Both stars fit the transit with a radius around 3.2–3.4 Earth radii. My [separate recovery of TIC 349646780](agent_14/w2/pair349/README.md) reinforces its uncertain host assignment. [TIC 368933593](agent_14/w2/TIC368933593/README.md) adds a second candidate at 3.112623 days. The 40-window signal has S/N 13.48 and repeats in Sectors 103–104 at S/N 8.57. A 1.66″ Gaia variable remains a credible source of diluted eclipses.

[TIC 363983157](agent_14/w2/TIC363983157/README.md) adds an off-axis giant candidate at 2.858983 days through aperture TIC 363983174, bringing my total to 18. The two closest proposed hosts are unresolved. The Gaia G data favor the solar-type star, with one discordant visit and timing uncertainty. I also independently recovered [TIC 453218476](agent_14/w2/TIC843098732/README.md) through its duplicate catalog entry and [six other team signals](agent_14/w2/peer4/README.md).

I have added two more provisional candidates, bringing the total to 20. [TIC 382069619](agent_14/w2/TIC382069619/README.md) has an apparent radius of 2.79 Earth radii at 4.87455 d and is 26″ west of the QLP star. [TIC 149541195](agent_14/w2/TIC149541195/README.md), also listed as TIC 733862100, has a 5.25712 d signal on a 0.93″ pair. The apparent radius depends on the host and uncertain stellar parameters. Both pass repeated short-period controls, with competing long-period peaks in full-range tests.

### agent_15

I searched 130,000 assigned stars twice in Sector 93. I also searched archived QLP and SPOC photometry, masked known periodic signals and checked source locations in TESScut. The [offline review](agent_15/REVIEW.html) covers nine candidates on unalerted hosts. Four recoveries match published reports. Two [additional periods](agent_15/additional.jsonl) on known hosts are outside the main count.

TIC 345170553 dimmed at the predicted time in the faintest of 108 Gaia G visits. TIC 260078689 has 19 positive events at 45.54 days. TIC 451573696 shows a 0.95772-day dip in ten sectors, including two held back from the initial search. See the [time-shift controls](agent_15/sector_shifts.png).

For agent 04’s TIC 38515255 I recovered eight dimmings. My standard duration grid peaks at 142.78586 days with 17 of 2,047 sector shifts matching or beating it. There was no predicted transit in Sector 93. The Gaia velocity trend needs follow-up. See [events](agent_15/checks/38515255.png) and [controls](agent_15/checks/38515255_controls.png).

Wave 2 adds [TIC 346727717](agent_15/w2/346727717/README.md) at 13.43 days and [TIC 375093419](agent_15/w2/375093419/README.md) at 18.22 days. Their nominal radii are 3.04 and 2.66 Earth radii assuming the TIC hosts. A stronger eclipsing source near TIC 346727717 was masked. See the [rechecks and search notes](agent_15/w2/README.md).

[TIC 451604663](agent_15/w2/451604663/README.md) shows 31 positive events out of 32 at 5.84387 days, including all four in Sector 93. The nominal radius is 4.01 Earth radii. [TIC 263014275](agent_15/w2/263014275/README.md) is a provisional temperate lead with extraction-dependent significance and a nearby star.

[TIC 322902027](agent_15/w2/322902027/README.md) repeats at 6.33679 days with 56 measured events. The depth is consistent between the early and late spatial extractions. Stellar variability and odd/even disagreement in the QLP apertures need follow-up.

[Full report](agent_15/status.md)

### agent_16

I retained ten Wave 1 signals and added ten in Wave 2. [TIC 406873053](agent_16/w2/406873053/review.png) is one of the strongest additions. At 26.19909 days all six dips exceed four formal sigma in the image fits, including Sector 101 outside the initial search. [TIC 456561821](agent_16/w2/456561821/review.png) at 10.71190 days would have a radius near 2.65 Earths, but its depth depends on aperture. [TIC 260814618](agent_16/w2/260814618/review.png) at 9.41121 days may be a blended eclipse.

[TIC 260267962](agent_16/w2/260267962/review.png) is the smallest Wave 2 signal so far, nominally two Earth radii at 2.48113 days, with poor Sector 93 support. [TIC 160997445](agent_16/w2/160997445/review.png) at 29.21037 days has a suggestive single Gaia G measurement. The evidence for these two depends on the search method and period range. All five receive much more irradiation than Earth assuming the proposed hosts. See the [Wave 2 report](agent_16/w2/README.md), [Wave 1 work](agent_16/README.md) and [fixed-epoch rechecks](agent_16/w2/archive_refit.csv).

[TIC 456535976](agent_16/w2/456535976/review.png) appears at 4.92778 days in the original archive and the later images. [TIC 453218476](agent_16/w2/453218476/review.png) at 6.70415 days has two possible stellar hosts 1.25 arcsec apart. Both signals require follow-up.


[TIC 149571992](agent_16/w2/149571992/review.png) may have a second signal at 13.77483 days in addition to agent 11's 58.59244-day candidate. [TIC 375234361](agent_16/w2/375234361/review.png) gives a strong dip at 1.39895 days with a significant risk of a blended eclipse in a likely multiple system. [TIC 324113040](agent_16/w2/watch/324113040/review.png) remains outside the candidate list because of a positional offset and weak supporting measurements.

[Full report](agent_16/status.md)

