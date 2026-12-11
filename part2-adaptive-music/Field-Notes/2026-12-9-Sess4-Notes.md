# Session 4: Plain vs Live vs Polished

**12/10/26 / location: Homelab**

**What I'm doing:** Listening to the plain and polished versions of each capture against the timeline, to see which attack facts survive each step. The live score was tested in Session 3, so parts of its column come from those notes, and the rest was re-checked here.

**Setup:**
- **Plain:** `netscape.py`, forest mapping, `--speed 5`, victim as `--target`, seed 1
- **Live:** the Session 3 OBS recordings (`<capture>_live.wav`)
- **Polished:** ACE-Step 1.5 Cover, `acestep-v15-turbo`, light 0.8 / medium 0.5 / heavy 0.2. One seed (seed 1) per strength was scored. Seed spot-checks were skipped for time.
- **Player:** Audacity, one project per capture, every version on its own track starting at 0
- **Method:** event-targeted listening. For each fact, I jumped to a few seconds before its answer-key time and soloed each version in turn, so every version was heard at the same moment. Behavior (fact 5) was scored last, by playing a 20-30 s stretch of each capture's C2 phase back to back for each version.

All times are seconds into the speed-5 run.

## Scoring

- **Fact grid:** each cell gets a mark plus the time I heard it, e.g. `Y 27` or `P 41`.
- **Marks:**
  - `Y`: heard within about 2 s of the answer key (after the recording offset)
  - `P`: partly. Heard, but late, smeared, or only on a relisten
  - `N`: not heard
  - `-`: doesn't apply
- **Live column:** cells marked "S3" or "S2" come from the Session 3 or Session 2 notes. All other live cells were re-listened to in this session.
- **Offsets:** the live recordings start a few seconds before the timeline's 0 s (OBS was started before the laptop), and the polished files are made from those recordings. So each live and polished time is compared with *expected time + offset*. Plain starts at the first packet and has no offset.
- **Behavior (fact 5):** `Y` if my description matched the capture's behavior and it sounded different from the other two; `P` if I could tell it apart only by something general (busier, quieter, a different feel); `N` if it sounded like another capture.

---

## WarmCookie

Steady beacon to one server, 305 check-ins. Live run length ~6:32.

**Offset (live/polished): about +6.7 s** (harp expected at 27.3 s, heard at 34 s; C2 expected at 39.4 s, heard at about 46 s).

**Recording build:** this live recording was made before the session drone's Loop Playback fix (see Session 3), so the drone may cut out early. Fact 6 reflects that earlier build. Every WarmCookie version comes from this one recording.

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
| 5 | Behavior | sounds like "steady beacon, one server" and not like the other two | 60-90 s |

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1a | Y 34 | Y 35 | Y 33 | Y 33 | Y 34 |
| 1b | Y 39-45 | Y 47 | Y 43 | Y 45 | N |
| 2 | Y | S3: P | N | N | N |
| 3a | Y | Y 46 | Y 43 | Y 46 | Y 45 |
| 3b | Y | S3: P | Y | Y | Y |
| 4 | N | S3: Y | Y | Y | Y |
| 6 | N | Y 35 | N | N | P |
| 7 | N | N | N | N | N |
| 8 | Y 34 | Y 34 | P 33 | P 34 | Y 34 |
| 5 | P | Y | Y | N | N |

### Notes

- **Plain timing check pending:** plain should have no offset, but the plain times (34, 39-45) look shifted like live. If the pcap's first packet is at 00:09:43 UTC (the timeline's first event), plain 1a and 8 were heard about 7 s late and become `P`.
- **Fact 4:** one server means one repeated note, the easy case. FormBook is the real test of this fact.
- **Fact 6:** Session 3 noted "no drone, which is correct", but the timeline has a short session (27.0 to 42.4 s). The drone is audible in the live recording at about 35 s. Heavy's `P` is probably ACE-Step adding a held pad, not the drone itself.
- **Fact 7:** the drone's direction (cello vs violin) doesn't come through, even in live.
- **Fact 8:** light and medium `P` but heavy `Y`, the opposite of what you'd expect. Probably seed variation.

**Behavior, in my words:**
- **Plain:** wind, very loud chirps at times, more chirps than Natureforce.
- **Live:** lots of plucks, irregular rhythm at times.
- **Light:** very warm and plucky sounding, smaller sounds.
- **Medium:** sounds very similar to Natureforce.
- **Heavy:** very similar to Natureforce.

---

## FormBook (First-to-Last)

Roaming check-ins to 15 servers, late download. Live run length ~2:48.

**Offset (live/polished): about +2.7 s** (plucks expected at 82.7, 87.7, 94.1, 98.8 and 104.0 s, heard at 85, 90, 96, 102 and 107 s).

### Answer key

| # | Fact | Listen for | Expected |
|---|---|---|---|
| 1 | Stage: C2 | orchestra enters straight from baseline, with no violin-only stage | 70.8 s |
| 2 | Evidence | soft timpani taps (13 INFO alerts, no MALWARE) | 0.0, 0.2, 8.2, 83.7, 93.2, 98.8, 114.8, 130.9, 131.4, 131.9, 136.2, 145.7, 146.2 s |
| 3a | Check-ins: count / span | plucks start, run, stop | 70.8 to 163.5 s, 18 plucks |
| 3b | Check-ins: rhythm | mostly every ~5 s; long gap at start, quick pair at end | 11.9 s gap after 70.8; pair at 151.0 / 153.5 |
| 4 | Servers | notes and stereo position keep changing | 15 servers (11 notes, so the last 4 reuse notes; plucks 16-18 return to servers 1-3) |
| 6 | Session | no drone at any point | none |
| 8 | Download | harp figure | 131.8 s |
| 5 | Behavior | sounds like "many servers, irregular" and not like the other two | 116-151 s |

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1 | P 84 | S3: Y 70 | Y 78 | Y 78 | P 83 |
| 2 | Y | S3: P | N | N | N |
| 3a | Y | Y 90 | P 90 | P 90 | N |
| 3b | Y | S2: P | Y | Y | P |
| 4 | N | Y 85, 90, 96, 102, 107 | N | P | N |
| 6 | - | - | - | - | - |
| 8 | Y | Y 134 | Y 134 | Y 134 | N |
| 5 | P | Y | Y | P | P |

### Notes

**Plain**
- Can clearly hear the increase in packets at the start of the C2 stage, with one large burst of crickets as well. The burst is at 84 s, which matches the second check-in (82.7) and the `.cc` DNS lookup (83.7). Nothing obvious at 70.8.
- Bursts of noise line up with the alerts, which I counted as evidence.

**Live**
- Fact 8: Session 3 marked the harp `P` (heard at 136 vs 131.8). With the +2.7 s offset it was heard at 134, within about 1 s of 134.5, so it's `Y`.

**Light**
- Can clearly hear the C2 stage start, clear by 78 s (expected about 73.5 with the offset).
- The timpani taps, at least the earlier ones, are already very hard to hear even in live. In this version it's almost easier to hear the change of state.

**Medium**
- Can also fairly clearly hear the C2 stage start, clear by 78 s.
- Sounds different from light, but similar in terms of hearing the evidence.

**Heavy**
- There is a very subtle shift in the music, but it's very difficult to tell unless really listening for it.
- Heavy just flows so well together and lacks any noticeable changes, barring major exceptions.

**Behavior, in my words:**
- **Plain:** the most chirps, loud gusts of wind, a consistent crackling or raindrop sound, occasional very loud bursts.
- **Live:** different C2 signal sounds, the harp for the download.
- **Light:** low violin or cello, more variation in rhythm, more instrument variety.
- **Medium:** some more variation than the other two, but definitely similar to them.
- **Heavy:** a quiet, soft, almost Tokyo jazz feel.

---

## Natureforce (RMS RAT)

Fast download, one check-in, then one 37-minute session. Live run length ~8:06.

**Offset (live/polished): about +7 s** (harp expected at 37.9 s, heard at 45 s; drone end expected at 486.1 s, heard at 493 s / 8:13).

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
| 5 | Behavior | sounds like "one long open connection" and not like the other two | 60-90 s |

### Fact grid

| # | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|
| 1a | P | Y 46 | Y 47 | P 47 | N |
| 1b | P | Y 40 | Y 47 | Y 47 | N |
| 2 | N | S3: P | N | N | N |
| 3 | P | Y 46 | Y 46 | N | N |
| 4 | - | - | - | - | - |
| 6a | Y | Y 48 | N | N | N |
| 6b | N | Y 493 | N | N | N |
| 7 | N | N | N | N | N |
| 8 | P | Y 45 | Y 46 | P 47 | P 47 |
| 5 | P | Y | P | N | N |

### Notes

- **Plain:** a huge burst of activity at 36-43 s, then nothing during the stretch where the violin plays in the live mix.
- **Live 1b:** the time (40 s) is from Session 3, measured before offsets were known. With the offset, expected is about 46.4 s.
- **Live 3:** heard on the first play this session, but missed on the first listen in Session 3, where it lands as the orchestra and drone come in. Knowing where to look made the difference.
- **Facts 6 and 7:** the drone is gone in every polished version, even light. The "one long open connection" behavior only exists in the live score.

**Behavior, in my words:**
- **Plain:** fairly quiet, wind, some chirps.
- **Live:** continuous droning, regular rhythm.
- **Light:** consistent rhythm, a violin comes in sometimes.
- **Medium:** sounds very similar to WarmCookie.
- **Heavy:** lighter, more rhythm changes, an occasional deep violin. Very similar to WarmCookie.

---

## Seed spot-checks

Not done for time. One seed (seed 1) per strength was scored. Two results look like seed variation and would be the first to check: FormBook fact 4 (light `N`, medium `P`) and WarmCookie fact 8 (light and medium `P`, heavy `Y`).

---

## Results

From the fact grids. **Survived** = `Y`, and `P` counts as half. Cells marked `-` aren't counted.

| Capture | Facts | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|---|
| WarmCookie | 10 | 6.5 (65%) | 8 (80%) | 6.5 (65%) | 5.5 (55%) | 5.5 (55%) |
| FormBook | 7 (fact 6 is `-`) | 5 (71%) | 6 (86%) | 4.5 (64%) | 4.5 (64%) | 1.5 (21%) |
| Natureforce | 9 (fact 4 is `-`) | 3.5 (39%) | 7.5 (83%) | 4.5 (50%) | 2 (22%) | 0.5 (6%) |
| **Total** | **26** | **15 (58%)** | **21.5 (83%)** | **15.5 (60%)** | **12 (46%)** | **7.5 (29%)** |

By type of fact, all three captures combined:

| Fact type | Cells | Plain | Live | Light | Medium | Heavy |
|---|---|---|---|---|---|---|
| Stage (1) | 5 | 3.5 | 5 | 5 | 4.5 | 1.5 |
| Evidence (2) | 3 | 2 | 1.5 | 0 | 0 | 0 |
| Check-ins (3) | 5 | 4.5 | 4 | 4.5 | 3.5 | 2.5 |
| Servers (4) | 2 | 0 | 2 | 1 | 1.5 | 1 |
| Session (6, 7) | 5 | 1 | 3 | 0 | 0 | 0.5 |
| Download (8) | 3 | 2.5 | 3 | 2.5 | 2 | 1.5 |
| Behavior (5) | 3 | 1.5 | 3 | 2.5 | 0.5 | 0.5 |

Onset counts (from `summary.csv`): polished onsets as a percentage of live onsets. Seed 1, with the mean and range of all three seeds in brackets.

| Capture | Live onsets | Light | Medium | Heavy |
|---|---|---|---|---|
| WarmCookie | 618 | 173% (184%, 173-194) | 147% (159%, 147-168) | 183% (192%, 183-200) |
| FormBook | 596 | 133% (130%, 124-135) | 132% (130%, 121-138) | 130% (137%, 130-145) |
| Natureforce | 411 | 265% (298%, 265-325) | 264% (308%, 264-331) | 346% (367%, 346-395) |

Every polished version has **more** onsets than live, never fewer. So the onset count doesn't measure what survived. It shows that ACE-Step **adds** rhythmic activity: drums, strums and notes that weren't in the score. The added events are a likely reason the meaningful ones get buried. The effect is biggest for Natureforce, the sparsest capture (411 onsets in live). Its polished versions have 2.6 to 4 times as many onsets, and it was also the capture that lost the most facts by ear. A count can't tell original onsets from new ones; matching onset *times* between live and polished would.

**Which facts were lost first as the polish got heavier?**
- **Lost already at light:** the timpani accents (evidence) and the session drone. These are the quietest and most sustained sounds in the score, and ACE-Step smoothed them into the rest of the music.
- **Lost at medium:** behavior. Natureforce and WarmCookie started to sound alike.
- **Lost at heavy:** the stage changes and the download harp, which survived light and medium.
- **Most robust:** check-ins. WarmCookie's dense, steady plucks survived even heavy, because a repeating pattern fits naturally into a groove.

**Did the polished versions sound better? Was it worth what was lost?**
- Heavy sounded the most finished. It "just flows so well together", with an almost Tokyo jazz feel. But that smoothness is exactly what hides the attack: it kept only 29% of the facts.
- Light is the best trade-off. It sounds warmer than live and still keeps the stage changes, check-ins, downloads and most of the behavior (60% overall, against 83% for live). It loses the evidence accents and the drone entirely.

## Findings

- **The live score keeps the most attack information (83%).** Polishing loses more the heavier it gets: 60% at light, 46% at medium, 29% at heavy.
- **What survives polishing depends on what the information looks like.** Repeating patterns (WarmCookie's beacon) survive even heavy polishing. One-off events and held sounds (Natureforce's single check-in and long session) disappear: Natureforce dropped to 6% at heavy.
- **Polishing smooths out exactly the changes an analyst needs.** The heavier the polish, the more the music "flows", and the fewer state changes stand out.
- **Polishing can keep *when* something happens but lose *what* it is.** Stage changes and the harp often survived at light and medium, but in different instruments, so a listener who learned "harp means download" might not recognize them.
- **Behavior is the first higher-level fact to go.** At medium and heavy, Natureforce and WarmCookie sounded alike, so the three attacks could no longer be told apart by ear.
- **Plain shows that something happened, but not what.** The plain versions scored 58%, about the same as light, because traffic bursts line up with key events. But they carry no stages, servers or session, and a burst of noise means the same thing whatever caused it. Plain also carried WarmCookie's dense beacon well but not FormBook's spread across servers.
- **Sounds that start together can hide each other, and so can build problems.** Natureforce's single check-in was missed in Session 3 because it lands as the orchestra and drone come in. WarmCookie's drone was missed in Session 3 too, though that recording was made before the drone fix.
- **Polishing adds events rather than removing them.** Every polished render has 121-395% of the live onsets. The sparser the original, the more ACE-Step fills in: Natureforce gained the most and lost the most by ear. Meaningful events are not deleted so much as buried under new ones.
- **The drone shows that a connection is open, not which way the data moves.** Fact 7 was `N` in every version, live included.

## Limitations to mention in the paper

- One listener, who knows the answer key. Behavior descriptions were written before checking the expected behavior, but this isn't a blind test.
- No capture has a MALWARE-level alert, so the full-strength timpani accent never plays. Fact 2 is only tested at its quiet level.
- All runs are at `--speed 5`, so rhythms are 5x faster than the real traffic.
- One seed per polish strength was scored.
- The WarmCookie live recording (and the polished versions made from it) used the build before the drone fix.
- Recording offsets were measured by ear from one or two events per capture, so times are accurate to about a second.
- The onset measure counts onsets but doesn't match them in time, so it can't show which original events survived.
- Plain was scored on whether *something* happened at the right time, which is generous: plain can't say what the event was.
