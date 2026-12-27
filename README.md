# Planet search in TESS Sector 93

AI agents searched the light of 2.2 million stars, measured by NASA's TESS telescope, for planets passing in front of them.

**No planet is confirmed.** The search gave 429 signals. 37 of them passed the vetting and were on none of the public
lists compared on 26 December 2026. 13 of those also hold up in a second measurement, 11 at the
same period and 2 at a simple fraction of it. Every one of them still has an open doubt, mostly that a close neighbour or
a pair of stars causes the dip. 83 signals are false alarms, 50 are in other people's lists too, 149 were never
vetted.

**Start here: [CONTEXT.md](CONTEXT.md).** It has the full story, all signals, the method, the dead ends and the next steps.
The table for programs is [findings/candidates.csv](findings/candidates.csv).

## Try it

Python 3.11 or newer.

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python code/check_candidate.py
```

In about 15 seconds this finds the strongest new candidate again, a dip every 20.76 days in star TIC 271725587:

```
TIC 271725587: 43 sectors, 114236 points, BTJD 1326 to 4046
  listed   period 20.76085 d, epoch 3851.1515, duration 1.82 h
  fold     depth 2939 ppm, S/N 19.9 over 43 events (19.3 without the strongest one)
           0 of 1000 random clock shifts are as deep
           odd/even difference 0.2 sigma, half-phase dip 0.0 sigma (both should be small)
  search   133663 periods from 1.00 to 41.5 d, listed period not given:
           strongest is 20.76081 d (SDE 40.0) = the listed period
```

A dip that repeats is a candidate, not a planet. Two stars that eclipse each other can look the same.

## Terms

No licence has been chosen for the code and text yet. The TESS data are public; sources and credits are in
[data/README.md](data/README.md) and [CONTEXT.md](CONTEXT.md).
