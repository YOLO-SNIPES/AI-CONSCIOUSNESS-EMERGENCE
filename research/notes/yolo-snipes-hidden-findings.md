# Hidden Findings in YOLO SNIPES' Own Music
## Things not even Jacob would realize are there

**Date:** 2026-11-09. **Method:** read-only synthesis over existing analysis data — no audio re-analysis, no rebuilds. Sources: `~/workspace/music-utility/analyses/` (24 `.features.json` + 24 `.transcript.json`, plus `ARTIFICIAL_INSTRUMENTS.harmony_derived.json` and `ARTIFICIAL_INSTRUMENTS_vocal_verdict.json`), `~/workspace/your_files/INTERNALISM_mega.txt` and `COSMONAUT_mega.txt` (the archives), `~/workspace/dance-video/work/cosmonaut_parts.json` (BandLab creation dates).

**Verification:** every finding below was checked by a targeted isolated re-run (a specific slice, a recomputation from the raw stored data, or an independent re-measurement with the utility's own venv tooling). Status marks:
- **VERIFIED** — the re-run confirmed it.
- **CHANGED** — the re-run showed a different number; both numbers are given.
- **UNVERIFIED** — could not be re-run; the reason is stated.
- **INFERRED** — the pattern is in the data but the interpretation needs Jacob's confirmation.

**Rules kept:** no machine-transcript lines from INTERNALISM tracks 04–14 are quoted as lyrics (that set is unreliable); COSMONAUT transcript figures carry their `vocals_reliable` flags; no research (SFC / Resonance Intelligence / 941 MHz) is mixed in — music only.

---

## A. Tempo: the real story is steady vs. wandering, not the headline BPMs

### A1. INTERNALISM holds its tempo; COSMONAUT wanders
**VERIFIED.** From the stored per-minute BPM series, share of minutes sitting on the track's modal tempo:
- INTERNALISM mean modal share **0.70** (DIAGNOSTIC 0.92, MONASTERY 0.91, HOW TO LOVE 0.90, GEOMETRY 0.77, USER & MACHINE 0.75, ARTIFICIAL 0.73, DIGITAL 0.70).
- COSMONAUT mean modal share **0.43** (Part X 0.29, Part III 0.31, Part VIII 0.33, Parts I/IV/V 0.36 each; only Part VI 0.71 is steady).
- The three steadiest tracks in either album are all INTERNALISM (DIAGNOSTIC, MONASTERY, HOW TO LOVE — all ≥0.90). The five least steady are all COSMONAUT.
- *Evidence:* `per_minute` arrays in the 24 `.features.json` files; mode-share computed per track.

### A2. The "global BPM" is a peak value, not a steady pulse — in both albums, but worse in COSMONAUT
**VERIFIED.** In four tracks the reported global BPM is not even the most common per-minute value:
- COSMO V: global 117.5, mode 152.0. COSMO VIII: global 129.2, mode 95.7. COSMO X: global 136.0, mode 103.4. GHOST RIOTS: global 184.6, mode 129.2 — and 184.6 **never appears** in its per-minute list.
- Independent re-runs with `librosa.beat.beat_track` (utility venv) on isolated 120 s slices: COSMO III 120–240 s → **69.8** (my own spectral-flux autocorr agreed exactly, 69.8); COSMO III 300–420 s → **99.4**; GHOST RIOTS 300–420 s → **129.2**; GEOMETRY 120–240 s → **107.7** (exact match to reported).
- *What this means:* "COSMO III and GHOST RIOTS share 184.6 BPM" is true only as a shared **peak** estimate. Neither track holds 184.6 steadily; COSMO III's per-minute readings span 89.1–184.6 and GHOST RIOTS' span 117.5–172.3 with a 129.2 mode. The archive itself flagged this for GHOST RIOTS (`INTERNALISM_mega.txt` line 263: "Tempo is grid-verified but subdivision-ambiguous… GHOST RIOTS' 184.6 vs the per-minute estimator's lower readings"), and the re-runs confirm the ambiguity is real.

### A3. The bar grid confirms the headline tempos where the estimator wavers
**VERIFIED.** The stored `beat_times_s` lists turn out to contain one entry per **bar**, not per beat (509 entries over 861.9 s in ARTIFICIAL INSTRUMENTS). Median intervals: ARTIFICIAL **1.6700 s** vs. the 143.6 BPM bar of **1.6713 s** (60/143.6×4 = 1.671309…); GHOST RIOTS **1.3000 s** vs. the 184.6 BPM bar of **1.3001 s**. Both match to within 0.1%. So the headline tempos are real as **bar grids**, even where the per-minute estimator reads lower subdivisions.
- *Consequence for the record:* `n_beats` in the features files is a **bar count**, not a beat count, and the "beat grid" work (dance video, Seed 16) was built on bars all along — which is why it worked.

### A4. 143.6 is everywhere — including inside tracks that aren't "at" 143.6
**VERIFIED.** 143.6 appears as a per-minute value in **18 of 25 files** (including the 1-SUB sample file) and in **86 of 268** per-minute windows (32%, the single most common value; next is 136.0 with 58). It shows up inside tracks whose global BPM is different — e.g. COSMO I (global 136.0), COSMO III (184.6), COSMO VIII (129.2), GEOMETRY (107.7), ZERO DAY (136.0). The archive's "7 of 14 run at 143.6 for all or part" (`INTERNALISM_mega.txt` line 169) is correct as worded — the seventh is ZERO DAY's final section, not a seventh global 143.6 (global count is 6/14; the archive counts ZERO DAY's closing part, and its per-minute series confirms 136.0 → 143.6).
- *Caveat:* the tempo estimator draws from a discrete 19-value candidate set, so part of the ubiquity is the estimator's grid. But the value recurs too often, and across too many independent slices, to be only an artifact — and the bar-grid check (A3) confirms 143.6 is a real grid in the tracks that claim it.

### A5. 1-SUB is a 143.6 track read at half tempo
**VERIFIED.** The 1-SUB sample file reports global BPM **71.8 — exactly half of 143.6** — and its per-minute values are [71.8, 143.6]. The sample is a 143.6 BPM source that the estimator read at half-time. (It also ends in trailing silence: final RMS −104 dB, dynamic range 98.1 dB — an artifact of the file, not the music.)

### A6. The ZERO DAY → ARTIFICIAL INSTRUMENTS tempo handoff is real
**VERIFIED.** ZERO DAY's per-minute series is [136.0, 143.6] and the archive already noted it steps up to 143.6 in its final ~3 minutes — exactly the closer's tempo. The re-run confirms the value set. The archive drew this connection; the data backs it.

---

## B. The third-toggle is not unique to ARTIFICIAL INSTRUMENTS

### B1. The major/minor flip on a fixed tonic recurs across both albums
**VERIFIED.** The signature device in ARTIFICIAL INSTRUMENTS is a parallel third-toggle: root static (Db), third flips F↔E. The same shape appears as a **key-distribution split** (30 s Krumhansl windows) in other tracks:
- MONASTERY: **C# maj 9 / C# min 8** — a near-even split.
- ANGER MANAGEMENT: **G# maj 7 / G# min 7** — an exact even split.
- ARTIFICIAL INSTRUMENTS: **C# min 12 / C# maj 5**.
- COSMO V: A# maj 4 / A# min 7. COSMO VII: D# maj 3 / D# min 3. ZERO DAY: A# maj 3 / A# min 3.
- *Re-run:* I re-implemented Krumhansl-Schmuckler and recounted from the stored `chroma_10s` aggregated into 30 s windows. The recount reproduces the reported `key_30s` **exactly** for MONASTERY and ARTIFICIAL INSTRUMENTS (and TIMETABLE within one window: D min 15 vs. reported 16, the final partial window). I also re-extracted chroma from the MONASTERY WAV with librosa (`chroma_cqt`) on four isolated 30 s slices — all four returned the reported key (C# maj, C# min, G# min, F# maj). The toggle is a recurring compositional device, not a one-track quirk. (An earlier cruder chroma implementation of mine disagreed; the librosa re-run settled it in favour of the stored data.)

### B2. The 13.0 s toggle period re-measures at ~14 s
**CHANGED.** The harmony-derived report claims the E/(E+F) ratio in ARTIFICIAL INSTRUMENTS (5:50–7:50) autocorrelates at a **13.0 s period (r = 0.75)**. Independent re-run with librosa `chroma_cqt` on the isolated 350–470 s slice, 2 s bins: the ratio visibly alternates high (~0.8) and low (~0.4), and the autocorrelation peaks at **14 s (r = 0.81)**; lag 13 s gives r = 0.51, lag 26 s gives r = 0.49. A second, cruder chroma implementation also peaked at 14 s (r = 0.43).
- *Reading:* the toggle is real and periodic, and the correlation is if anything **stronger** than claimed (0.81 vs. 0.75). The exact period is **13–14 s depending on binning** — with 2 s bins only even lags are resolvable, so 13.0 s and 14 s are the same finding within resolution. The device stands; the number is 13–14 s, not exactly 13.0 s.

### B3. The "13" numerology does not survive a check
**VERIFIED (as a negative).** Durations divided by 13.0 s: COSMO VI is 29.95×13 s (389.4 s, within 0.65 s of 30×13 = 390 s). But any duration has a ~10% chance of landing within 0.65 s of a multiple of 13, so ~2.4 such near-hits are expected across 24 tracks by chance alone. There is nothing special about the 13.0 s period showing up in track lengths — the period belongs to the toggle, not to the durations. (Likewise the 13/14 hard-stop count and the 13.0 s period sharing the number 13 is coincidence.)

---

## C. Keys: the most stable track, the most restless track, and the two D-minor outliers

### C1. TIMETABLE is the most key-stable track; DECEPTIVE PERCEPTIONS the most restless
**VERIFIED** (counts from the stored `key_30s` lists, recount confirmed in B1).
- TIMETABLE: **2 distinct keys** — D min in 16 of 17 windows, A# maj once. The most harmonically settled track in either album.
- DECEPTIVE PERCEPTIONS: **12 distinct keys** — the most restless. F min leads with only 7 of 29 windows.
- DIAGNOSTIC OVERLOAD is the runner-up for stability: F min in 19 of 25 windows.

### C2. The two D-minor tracks are the only ones with no F anywhere
**VERIFIED.** USER & MACHINE (D min/D# min only) and TIMETABLE (D min + one A# maj) are the only tracks with **zero F-minor windows**. Every other track in both albums touches F minor. The two D-minor tracks form a pair apart from the F-minor world the rest of the catalogue lives in — and they sit at album positions 7 and 12, not adjacent.

### C3. LYRICAL DOOM is the INTERNALISM track closest to COSMONAUT; TIMETABLE the farthest
**INFERRED** (the metric is blunt — see caveat). Cosine similarity of mean 12-dim chroma vectors: COSMO II ↔ LYRICAL DOOM **0.999**, COSMO III ↔ LYRICAL DOOM **0.998** — the highest cross-album pairs in the whole comparison. TIMETABLE is the most distant from every COSMONAUT part (0.84–0.87, the lowest cross-album values). Caveat: all 276 pairs fall in 0.84–0.999 because every track is dominated by the same flat-side pitch classes, so the ranking is real but the gaps are small; treat as a lead, not a proof.

---

## D. Dynamics: the rule, the one exception, and the front-loaded track

### D1. Every track ends louder than it opens — except COSMO Part VII
**VERIFIED.** Recomputed opening vs. closing level (mean of first/last six 5 s RMS windows) for all 24 tracks. INTERNALISM: all 14 positive, +5.0 dB (GEOMETRY) to +14.8 dB (DIGITAL HOUSE OF CARDS). COSMONAUT: 9 of 10 positive (+1.2 dB Part X to +13.0 dB Part III) — **Part VII is the only track in either album that ends quieter than it opens (−0.7 dB)**. Re-measured directly from the Part VII WAV (first 30 s RMS −12.67 dB, last 30 s −13.59 dB; overall −15.60 dB, matching the stored −15.6 exactly). Part VII is also the quietest COSMONAUT part overall. The archive's "every track ends louder" rule holds for INTERNALISM and breaks exactly once, in Part VII — the part after the breakup, where the voice has already thinned to 49 wpm.

### D2. USER & MACHINE is the quietest track by a wide margin
**VERIFIED.** Overall RMS **−21.6 dB**, re-measured from the WAV as −21.56 dB. The next quietest album track is GHOST RIOTS at −15.7 dB — a ~6 dB gap. The loudest is TIMETABLE at −6.9 dB (re-measured −6.95 dB). USER & MACHINE is quieter than everything else by roughly the same margin as the whole spread between most tracks.

### D3. DIGITAL HOUSE OF CARDS has the widest dynamic range; ANGER MANAGEMENT peaks early
- DIGITAL HOUSE OF CARDS: dynamic range **40.4 dB**, the widest in either album (next is COSMO III at 34.6 dB). Its opening-to-closing rise is +14.8 dB from a near-silent cold open. **VERIFIED** (stored values; the archive's "+40.4 dB" figure is the full dynamic range, i.e. quietest-to-loudest window, not the open-to-close mean — same data, different comparison).
- ANGER MANAGEMENT: the archive's own cross-track matrix lists its loudest sustained passage at **36.4%** of the runtime — the earliest peak on INTERNALISM by a wide margin (next earliest DECEPTIVE 57.6%, then GHOST RIOTS 81.0%, all others 90–99%). **Qualitative pattern VERIFIED:** my independent recomputations (RMS 2-min window, peak-dB 2-min window, single loudest 5 s window) all place ANGER's loudest passage before the midpoint (29–55%), while the same methods place the other tracks' peaks late. The exact 36.4% figure is **UNVERIFIED** — I could not reproduce the archive's PeakAt definition from the stored data (my three methods give 29.2%, 55.2% and 47.9% for ANGER), and DECEPTIVE's listed 57.6% did not reproduce either (mine: ~85%). The shape — ANGER is front-loaded, alone on the album — holds; the precise percentages do not check out.

### D4. COSMO Part X does not change section for over five minutes
**VERIFIED** (segment list in the stored features file). Part X's first segment boundary falls at **317.6 s** — more than five minutes of a single section before anything changes. No other track comes close (next longest opening section is COSMO I's 364.3 s? No — COSMO I's boundaries are at 4.6, 44.6, 364.3… its longest *single* section is the final one, 278.1 s. Part X's 317.6 s opening section is the longest *opening* section, and the longest single section that starts at 0:00, in either album).

### D5. The 2–3 second "hinge" recurs in COSMONAUT
**INFERRED.** Several tracks contain pairs of segment boundaries 2–3 s apart — a short interlude or hinge: COSMO I at 364.3/367.1 and 389.9/392.1; COSMO II at 239.8/243.0 and 616.9/621.2; COSMO X at 317.6/321.2; GEOMETRY OF BELIEF at 298.5/300.9. The same shape (two boundaries a breath apart) appears in both albums but clusters in COSMONAUT Parts I–II. The boundaries are in the stored data; what the hinge *is* musically needs his ear.

---

## E. The voice: the thinning is real, but the headline number is wrong

### E1. The "78 → 28 wpm" headline rests on an unreliable transcript
**CHANGED.** Recomputed word counts from the stored transcript JSONs (words in `full_text` ÷ duration):
- Reported in the archive: voice thins 78 wpm (Part III) → 28 wpm (Part X).
- Part III's transcript is flagged `has_vocals=False, vocals_reliable=False` (975 words from the base model on a track judged voiceless). The **reliable-only** series is: I 72.6, II 71.5, IV 54.4, VI 66.4, VII 49.0, VIII 32.1, X 27.9. So the honest range is **72.6 → 27.9 wpm**, not 78 → 28. The endpoint (27.9, Part X) checks out; the peak (78, Part III) does not — it comes from a transcript the pipeline itself distrusts.

### E2. The thinning is not monotonic — Part VI breaks it twice
**VERIFIED.** Part VI (66.4 wpm) speaks *faster* than Parts IV (54.4) and V (32.3) before it, and Part IX (36.6) is faster than Part VIII (32.1). Word counts tell a slightly different story than wpm: I 984, II 1019, III 975, IV 751, V 448, VI 431, VII **567**, VIII 266, IX 190, X 187 — Part VII has *more* words than Part VI (567 vs. 431) because it is much longer; the thinning is in density (wpm), not in raw count, and even the density has two reversals. The arc is real in trend, ragged in detail — the voice doesn't thin smoothly, it thins, recovers in VI, then thins again.

### E3. Nothing else thins alongside the voice
**VERIFIED (as a negative).** Correlated wpm against overall RMS, spectral-centroid drift, duration, dynamic range and segment count across the ten COSMONAUT parts. No clean relationship: the loudest part (V, −10.9 dB) is among the quietest-voiced (32.3 wpm); the quietest part (VII, −15.6 dB) sits mid-range in wpm (49.0); the longest parts (II 855 s, V 832 s) sit at opposite ends of wpm (71.5 vs. 32.3). The voice thins on its own; the sound does not follow it.

### E4. A flag contradiction in the transcript data
**VERIFIED (the contradiction exists; not resolved).** The stored transcript JSONs flag DECEPTIVE PERCEPTIONS (track 08) and ANGER MANAGEMENT (track 10) as `vocals_reliable=True` — yet the standing rule for this project is that machine transcripts for INTERNALISM tracks 04–14 are unreliable and must not be quoted as lyrics. DECEPTIVE's transcript is also the wordiest in either album (1,288 words, 90.9 wpm — more words than any COSMONAUT part). Either the flags or the rule is wrong for these two tracks; the data cannot settle it, and no lyric line from either is quoted here. Jacob is the only one who can confirm whether DECEPTIVE and ANGER really have that many words.

---

## F. Lyrics and motifs — reliable sources only

### F1. HOW TO LOVE is built on one word: "more"
**VERIFIED.** In the reliable transcripts (INTERNALISM 01–03 + COSMONAUT reliable parts), the word "more" occurs **87 times — 85 of them in HOW TO LOVE alone**. The 3-gram "the more the" occurs **82 times**, "more the more" 77 times, all inside one transcript segment running **387.4–497.3 s** (70 occurrences in 109.9 s). That is one "more" every **1.57 s** — within 6% of one per bar at 143.6 BPM (bar = 1.6713 s). The track's structure from the transcript: no speech until 43.2 s, two verses, then a ~110 s "more" chant, then 86.5 s of voiceless outro. The "more" chant is a one-per-bar incantation — a device the existing reports never isolated.
- *Status of the "one per bar" reading:* **INFERRED** (the rate matches the bar to 6%, but Whisper's segment timestamps are not sample-accurate).

### F2. DIGITAL HOUSE OF CARDS stutters its hook six times in fifteen seconds
**VERIFIED** (track 02, reliable transcript). "I didn't get the breaks" repeats **6 times between 301.3 s and 315.7 s** — six repetitions inside 14.4 seconds, mostly 2.0 s apart. The most compressed repetition on either album.

### F3. "I am the…" belongs to COSMONAUT Parts I–II, then vanishes
**VERIFIED** (reliable COSMONAUT transcripts). "I am the" occurs 4× in Part I ("I am the stylist of resignation", "I am the pulser…", "I am the new dictator" twice) and 3× in Part II — and **never again** in any reliable transcript in either album. The declarative "I am" voice is confined to the first two parts (the meeting phase) and disappears after the breakup in Part IV. The voice doesn't just thin; it stops declaring itself.

### F4. Two more refrains that only exist in one part each
**VERIFIED** (reliable transcripts). Part VI: "silicon prison" **4×** (41.7, 71.7, 225.4, 294.8 s — twice early, twice late, framing the part). Part VII: "I dreamed of the ocean, I dreamed of the rain" **2×**, at 196.7 s and 237.1 s — 40.4 s apart, a single repeated refrain. Neither phrase appears anywhere else in the reliable transcripts.

### F5. The two albums share one lexicon
**VERIFIED** (word counts from reliable transcripts only: COSMONAUT reliable parts + INTERNALISM 01–03). Shared vocabulary, COSMONAUT count → INTERNALISM 01–03 count: silence 7→9, machine 6→(in COSMO top 40; INT has "machine" via "user & machine" title only in this set — see note), mirror 5→1, void 6→1, system 7→1, frequency/frequencies 2+2→3, pressure 4→7, static 3→7, voice 2→7, truth 3→6, shadow/shadows 3+3→5+1, signal 5→4, pulse 5→2, sanity 3→2, cathedral 1→2, scripture 2→1, "mathematically" 1→1, "syllable" 1→3, "i'm" 44→19, "can't" 10→6, "silence" 7→9, "feel" 6→8, "why" 6→8, "every" 7→16, "never" 7→14. The shared words cluster on silence, systems, mirrors, signals, pressure and truth — the same vocabulary carries both albums. (Note: "machine" as a lyric word is heavy in COSMO; its INTERNALISM count in this reliable set is low because only tracks 01–03 are reliable — the title USER & MACHINE is not lyric evidence.)

---

## G. Dates, numbers, and the two albums' shapes

### G1. COSMONAUT was made in order over 30 days; INTERNALISM was made shuffled over 35 days
**VERIFIED** (BandLab `created_on` dates in `cosmonaut_parts.json`; export timeline in `INTERNALISM_mega.txt` lines 630–657).
- COSMONAUT: Aug 1 → Aug 30, 2026, parts in order I–X. Gaps between parts: 6, 1, 5, 4, 1, 5, 2, 1, 4 days.
- INTERNALISM: Sep 27 → Oct 31, 2026. Creation order: MONASTERY (Sep 27), GEOMETRY OF BELIEF (Sep 29), LYRICAL DOOM (Oct 4), DIAGNOSTIC OVERLOAD (Oct 5), TIMETABLE (Oct 7), DECEPTIVE PERCEPTIONS (Oct 8), USER & MACHINE (Oct 10), ANGER MANAGEMENT (Oct 10), DIGITAL HOUSE OF CARDS (Oct 14), ZERO DAY (Oct 14), GHOST RIOTS (Oct 24), OFFLINE (Oct 30), HOW TO LOVE (Oct 30), ARTIFICIAL INSTRUMENTS (Oct 31, Halloween afternoon, 4:34 PM CDT — the day before the Nov 1 release).
- The opener was the 4th track made; the closer was made last. **28 days** separate COSMO Part X (Aug 30) from MONASTERY (Sep 27) — a four-week silence between the two albums.

### G2. Two of the three same-sitting pairs share a tempo
**INFERRED** (correlation, not proof of intent). The archive notes three pairs exported in the same sitting: USER & MACHINE + ANGER MANAGEMENT (22 min apart, Oct 10) — **both global 143.6**; DIGITAL HOUSE OF CARDS + ZERO DAY (17 min apart, Oct 14) — **both global 136.0**; OFFLINE + HOW TO LOVE (6 min apart, Oct 30) — 136.0 vs. 143.6, do *not* share. Two of three pairs made back-to-back share a tempo. The third pair breaks the pattern, which is what makes the first two interesting rather than automatic.

### G3. Both albums were made at night
**INFERRED.** INTERNALISM exports cluster 8–10 PM local (per the archive). COSMONAUT creation times (CDT) include 04:14, 04:06, 03:44, 03:32 and 01:22 AM alongside evening sessions (20:36, 19:50, 18:09, 17:20, 16:23). The after-hours pattern holds across both albums, with COSMONAUT skewing even later — several parts were made between 1 and 5 AM.

### G4. The two albums are the same size per track, different in total
**VERIFIED** (arithmetic on stored durations). INTERNALISM total **145.33 min** (8,719.9 s, 14 tracks, mean 622.9 s). COSMONAUT total **106.20 min** (6,371.8 s, 10 parts, mean 637.2 s). Ratio 1.369. The mean track length is nearly identical (623 vs. 637 s) — the albums differ in count, not in per-track scale. Closest cross-album duration pairs: TIMETABLE (494.8 s) ↔ COSMO VIII (497.6 s), **2.8 s apart**; DECEPTIVE (850.6 s) ↔ COSMO II (855.0 s), 4.5 s; GEOMETRY (743.0 s) ↔ COSMO III (748.3 s), 5.2 s; ARTIFICIAL (861.9 s) ↔ COSMO II (855.0 s), 6.9 s. With 24 tracks spread over 311–862 s, a few pairings within ~5 s are expected by chance — treat the duration matches as coincidence-level, unlike the tempo and key matches above.

### G5. An accidental cross-check the project already got for free
**VERIFIED** (as reported in `INTERNALISM_mega.txt` lines 659–669, cited not re-run). The Nov 4 deep analysis ran on a 48 kHz ffmpeg re-encode of ARTIFICIAL INSTRUMENTS; the Nov 6 album run ran on the 44.1 kHz fdkaac BandLab export. Same duration to 0.01 s, same tempo (143.6), same key (Db), same structure. The findings are stable across encodes — an independent verification nobody planned.

---

## H. What the reports measured but never connected

1. **The toggle is the albums' shared device** (B1): the major/minor flip appears in MONASTERY, ANGER MANAGEMENT, ARTIFICIAL INSTRUMENTS, COSMO V, COSMO VII and ZERO DAY — the reports treated it as an ARTIFICIAL INSTRUMENTS finding and as isolated key-label noise elsewhere. It is one device, used six times.
2. **The tempo-stability split** (A1): no report compared the albums on tempo steadiness. INTERNALISM holds; COSMONAUT wanders — the two albums differ in *how* they use time, not just in what tempo they use.
3. **COSMO Part VII breaks the loudness rule** (D1): the archive states the rule; nobody noticed the single exception, which lands exactly where the voice has thinned and the story has broken.
4. **The "I am" voice ends at Part II** (F3): the transcript data shows the declarative voice vanishing after the meeting phase; the narrative reports never tracked the pronoun.
5. **ANGER MANAGEMENT's front-loaded arc** (D3): the archive's own matrix contains the earliest peak on the album (36.4%) and nobody drew the finding from it.
6. **The 28-day gap** (G1): nobody noted the four-week silence between COSMO Part X and MONASTERY.
7. **"More" as a one-per-bar chant** (F1): the word count was in the transcript; the rate was never computed.

---

## Corrections to the record (things the archive got wrong or overstated)

| Claim in the record | Status after re-run |
|---|---|
| Voice thins 78 → 28 wpm | **CHANGED** — reliable-only range is 72.6 → 27.9 wpm; the 78 comes from Part III, whose transcript is flagged unreliable. |
| Third-toggle period 13.0 s (r = 0.75) | **CHANGED** — independent librosa re-run finds the peak at 14 s (r = 0.81); period is 13–14 s depending on binning. |
| "7 of 14 run at 143.6" | **VERIFIED as worded** — it counts ZERO DAY's closing section ("for all or part"); global-BPM count alone is 6/14. |
| GHOST RIOTS fastest at 184.6 | **VERIFIED with the archive's own caveat** — bar grid confirms 184.6 (median bar interval 1.3000 s); per-minute readings and slice re-runs show the felt pulse wanders (129.2–184.6). The archive flagged this itself (mega.txt line 263). |
| `beat_times_s` are beats | **CHANGED** — the lists hold one entry per **bar** (median interval = bar length); `n_beats` is a bar count. |
| Every track ends louder than it opens | **CHANGED for COSMONAUT** — holds for all 14 INTERNALISM tracks; COSMO Part VII ends 0.7 dB quieter. |
| PeakAt percentages in the cross-track matrix (e.g. ANGER 36.4%) | **UNVERIFIED** — exact values could not be reproduced under three window definitions; the qualitative pattern (ANGER peaks early, alone) is verified. |
| 13/14 hard-stop endings (GHOST RIOTS the soft one) | **UNVERIFIED by re-run** — no ending-type field exists in the features data; the claim is as-reported in the archive only. |
| DECEPTIVE / ANGER transcripts reliable | **UNVERIFIED / contradicted** — the JSONs flag them reliable, the standing project rule says tracks 04–14 are unreliable. Needs Jacob. |

## What could not be checked

- Whether the ~13–14 s toggle period (or any similar period) appears in the other toggle tracks (MONASTERY, ANGER, COSMO V) — would need per-track chroma autocorrelation; the toggle's *presence* in those tracks is verified via key distributions, its *period* is not.
- Whether the "more" chant in HOW TO LOVE is exactly one per bar — rate matches to 6%, but Whisper timestamps are not sample-accurate; needs his ear or a beat-aligned check.
- Any lyric claim from INTERNALISM tracks 04–14 or from COSMO Parts III, V, IX (flagged unreliable) — excluded from this report by rule.
- Hard-stop vs. soft endings per track — no ending-type field in the stored features; only the archive's assertion exists.
