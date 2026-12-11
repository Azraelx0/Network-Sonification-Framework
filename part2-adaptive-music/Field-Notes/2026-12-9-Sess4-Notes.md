# Session 4: Plain vs Live vs Polished

**12/09/26 / location: Homelab**

**What I'm doing:** Listening to the plain and polished versions of each capture against the timeline, to see which attack facts survive each step. The live score was tested in Session 3, so its column is filled in from those notes. Only a few live items get re-checked.

**Setup:**
- **Plain:** `netscape.py`, forest mapping, `--speed 5`, victim as `--target`, seed 1
- **Live:** the Session 3 OBS recordings (`<capture>_live.wav`)
- **Polished:** ACE-Step 1.5 Cover, `acestep-v15-turbo`, light 0.8 / medium 0.5 / heavy 0.2. I fully listen to one seed per strength and spot-check the other two.
- **Player:** Audacity, so I can read exact times and see the spectrogram

All times are seconds into the speed-5 run.

## How to fill this in

- **Fact grid:** each cell gets a mark plus the time I heard it, e.g. `Y 27` or `P 41`.
- **Marks:**
  - `Y`: heard within about 2 s of the answer key
  - `P`: partly. Heard, but late, smeared, or only on a relisten
  - `N`: not heard
  - `-`: doesn't apply
- **Live column:** "S3" marks come from the Session 3 notes. Blank live cells are things Session 3 didn't check, so I re-listen to the live recording for those.

---

## WarmCookie

Steady beacon to one server, 305 check-ins. Live run length ~6:32.

### Answer key

| # | Fact | Listen for | Expected |
|---|---|---|---|
| 1a | Stage: infection | violin enters | 27.3 s |
| 1b | Stage: C2 | orchestra enters, groove drops back. A separate change from 1a? | 39.4 s (12 s after 1a) |
| 2 | Evidence | soft timpani taps (INFO only, there are no MALWARE alerts) | 0.3, 39.5, 39.9 s |
| 3a | Check-ins: count / span | plucks start, run, stop | 39.4 to 392.4 s, 305 plucks |
| 3b | Check-ins: rhythm | steady, dense pulse | median every 1.14 s (0.04 to 10.2 s) |
| 4 | Servers | all plucks on one note, centered | 1 server |
| 6 | Session: duration | drone in, drone out (short, 1.3 min real) | 27.0 to 42.4 s |
| 7 | Session: direction | low cello only, almost no violin (2.1 KB/s down, 0.03 up) | 27.0 to 42.4 s |
| 8 | Download | harp figure | 27.3 s |
| 5 | Behavior | sounds like "steady beacon, one server" and not like the other two | whole run |

**Note:** the timeline has a session to the C2 server from 27.0 to 42.4 s, but my Session 3 notes say "no drone, which is correct". It may have been masked by the harp and the violin starting at the same moment. Re-check this in the live recording.

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1a | | S3: Y 27 | | | |
| 1b | | | | | |
| 2 | | S3: P | | | |
| 3a | | S3: Y | | | |
| 3b | | S3: P | | | |
| 4 | | S3: Y | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | S3: Y 27 | | | |
| 5 | | S3: Y | | | |

### Notes per render

**Plain**
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Live (re-checks only)**
- C2 as its own change at 39.4 s?
- Drone from 27.0 to 42.4 s?

**Light** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Medium** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Heavy** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

---

## FormBook (First-to-Last)

Roaming check-ins to 15 servers, late download. Live run length ~2:48.

### Answer key

| # | Fact | Listen for | Expected |
|---|---|---|---|
| 1 | Stage: C2 | orchestra enters straight from baseline, with no violin-only stage | 70.8 s |
| 2 | Evidence | soft timpani taps (13 INFO alerts, no MALWARE) | 0.0, 0.2, 8.2, 83.7, 93.2, 98.8, 114.8, 130.9, 131.4, 131.9, 136.2, 145.7, 146.2 s |
| 3a | Check-ins: count / span | plucks start, run, stop | 70.8 to 163.5 s, 18 plucks |
| 3b | Check-ins: rhythm | uneven spacing | median 4.9 s (2.4 to 11.9 s) |
| 4 | Servers | notes and stereo position keep changing | 15 servers (11 notes, so the last 4 reuse notes) |
| 6 | Session | no drone at any point | none |
| 8 | Download | harp figure | 131.8 s |
| 5 | Behavior | sounds like "many servers, irregular" and not like the other two | whole run |

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1 | P 84 | S3: Y 70 | Y 78 | Y 78 | P 83 |
| 2 | Y | S3: P | N | N | N |
| 3a | Y | S3: Y 90 | P 90 | P 90 | N |
| 3b | Y | S2: P | Y | Y | P |
| 4 | N | S3: Y 85,90,96,102,107 | N | P | N |
| 6 | - | S3: Y (none) | - | - | - |
| 8 | Y | S3: P 134 | Y 134 | Y 134 | N |
| 5 | | S3: Y | | | |

### Notes per render

**Plain**
1. Can clearly hear increase in packets at the start of the C2 stage, one large burst of crickets as well.
2. Burst of noise is a sign of evidence.

**Light** (seed: 1, length: ____)
1. Can clearly hear the C2 stage start.
2. At least for the earlier occurances it's already very hard to hear these even in the live. In this one it's almost easier to hear a change in state.
**Medium** (seed: 1, length: ____)
1. Can also fairly clearly hear the C2 stage start.
2. Different to the light version but similar in terms of hearing evidence.

**Heavy** (seed: 1, length: ____)
1. While there is a very subtle shift in the music it's very difficult to tell unless really listening for it.
Heavy just flows so well together and lacks any noticeable changes barring major exceptions.
---

## Natureforce (RMS RAT)

Fast download, one check-in, then one 37-minute session. Live run length ~8:06.

### Answer key

| # | Fact | Listen for | Expected |
|---|---|---|---|
| 1a | Stage: infection | violin enters | 37.9 s |
| 1b | Stage: C2 | orchestra enters | 39.4 s (1.5 s after 1a) |
| 2 | Evidence | soft timpani taps (INFO only) | 0.1, 37.9, 39.4, 41.6 s |
| 3 | Check-in | a single pluck (masked in Session 3) | 39.4 s |
| 4 | Servers | one note | 1 server |
| 6a | Session: start | drone fades in | 39.4 s |
| 6b | Session: end | drone fades out | 486.1 s (8:06) |
| 7 | Session: direction | low cello clearly louder than violin harmonics (6.3 KB/s down, 0.2 up) | 39.4 to 486.1 s |
| 8 | Download | harp, twice (two download alerts) | 37.9 s |
| 5 | Behavior | sounds like "one long open connection" and not like the other two | whole run |

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1a | | S3: Y 37 | | | |
| 1b | | S3: Y 40 | | | |
| 2 | | S3: P | | | |
| 3 | | S3: P 39 | | | |
| 4 | | - | | | |
| 6a | | S3: Y 40 | | | |
| 6b | | | | | |
| 7 | | | | | |
| 8 | | S3: Y 37 | | | |
| 5 | | S3: Y | | | |

### Notes per render

**Plain**
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Live (re-checks only)**
- Drone fades out at ~8:06?
- Cello clearly louder than the violin harmonics?

**Light** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Medium** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

**Heavy** (seed: ____, length: ____)
- Stages:
- Check-ins:
- Behavior:
- Anything wrong:

---

## Seed spot-checks

For the other two seeds of each strength, only check the facts that were `P` or borderline for seed 1. Does a different seed change the answer?

| Capture | Strength | Seed | Facts checked | Same as seed 1? | Notes |
|---|---|---|---|---|---|
| WarmCookie | light | | | | |
| WarmCookie | medium | | | | |
| WarmCookie | heavy | | | | |
| FormBook | light | | | | |
| FormBook | medium | | | | |
| FormBook | heavy | | | | |
| Natureforce | light | | | | |
| Natureforce | medium | | | | |
| Natureforce | heavy | | | | |

---

## Results

Fill this in at the end, from the fact grids. **Survived** = `Y`, and `P` counts as half.

| Capture | Facts | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|---|
| WarmCookie | 10 | | | | | |
| FormBook | 8 | | | | | |
| Natureforce | 10 (9 for live: fact 4 is `-`) | | | | | |
| **Total** | | | | | | |

Onsets kept by polishing (from `summary.csv`, seed 1, polished onsets / live onsets):

| Capture | Light | Medium | Heavy |
|---|---|---|---|
| WarmCookie | | | |
| FormBook | | | |
| Natureforce | | | |

Which facts were lost first as the polish got heavier?
-

Did the polished versions sound better? Was it worth what was lost?
-

## Findings

-

## Limitations to mention in the paper

- One listener, who knows the answer key. Writing the four questions before looking at the key helps, but this isn't a blind test.
- No capture has a MALWARE-level alert, so the full-strength timpani accent never plays. Fact 2 is only tested at its quiet level.
- All runs are at `--speed 5`, so rhythms are 5x faster than the real traffic.
