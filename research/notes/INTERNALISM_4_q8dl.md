# INTERNALISM — Album Synthesis
**YOLO SNIPES · 14 tracks · 145 minutes · Released November 1, 2026 · BandLab**

Analyzed track by track with the music utility, then synthesized across the whole album. Every number below comes from measured audio. Where the measurement is uncertain, it says so.

---

## How to use this document

This is the album-level summary. It is written to be fed into NotebookLM along with the per-track reports and style profiles (see "Feeding this into NotebookLM" at the end). Read this first for the big picture; go to the per-track reports for the detail behind any claim.

**Files in this set:**
- This report: `reports/INTERNALISM.md`
- Per-track reports: `reports/<TRACK_NAME>.md` (14 files, one per track)
- Per-track style profiles: `style_profiles/<track>.json` (14 files)
- Per-track arrangement templates: `style_profiles/<track>_template.json` (14 files)
- Combined album style profile: `style_profiles/internalism_album.json`
- Raw measurements: `analyses/*.features.json` and `analyses/*.transcript.json` (14 each)

---

## The album in one paragraph

INTERNALISM is two hours and twenty-five minutes of long-form dark electronic music that refuses to resolve. Every track is 5 to 14 minutes long. The tempo centers on 143.6 BPM. The harmony lives on the flat side of the keyboard — F minor, Eb minor, Db major, G# minor — and the recurring move is not a chord change but an ambiguity: a major third and a minor third sounding on the same root, a tonic that drifts instead of modulating, a key that narrows down to a single pitch. Nothing on this album fades out. Every track ends louder than it starts, most of them with a hard stop at full volume. A voice sings on the first three tracks and then disappears for the remaining eleven — the album's voice asks its questions early and leaves the instruments to answer them. The closing track, ARTIFICIAL INSTRUMENTS, is the one the whole album has been walking toward: it ends on ninety-five seconds of near-sine sub-bass in the dark, and then it stops.

---

## The tracklist

| # | Track | Length | Tempo (BPM) | Home key | Voice? | Ends |
|---|---|---|---|---|---|---|
| 01 | DIAGNOSTIC OVERLOAD | 12:03 | 129.2 | Eb min → F min | Yes | Loudest peak, hard stop |
| 02 | DIGITAL HOUSE OF CARDS | 9:27 | 136.0 | Eb min → C# min | Yes | Loudest, sinks dark |
| 03 | HOW TO LOVE | 9:44 | 143.6 | C# maj → G# min | Yes, leaves at 8:17 | Loud, dark, voiceless |
| 04 | MONASTERY | 10:21 | 143.6 | C# maj → C# toggle | No | Louder, minor side of toggle |
| 05 | OFFLINE | 5:34 | 136.0 | F min, static | No | Peak at 94% of runtime |
| 06 | LYRICAL DOOM | 11:13 | 136.0 | F → Eb min → F | No (ironic) | Absolute loudest |
| 07 | USER & MACHINE | 7:32 | ~143.6 | Eb min → D min | No | At peak, hard stop |
| 08 | DECEPTIVE PERCEPTIONS | 14:11 | 136.0 | F min → E min ↔ G maj | Unconfirmed | Loud, dark, a semitone off home |
| 09 | GHOST RIOTS | 8:46 | 184.6 | G# min | No | Dim-out — the only soft ending |
| 10 | ANGER MANAGEMENT | 10:16 | 143.6 | G# min → G# maj | Unconfirmed | Tonic major, muffled stomp |
| 11 | GEOMETRY OF BELIEF | 12:23 | 107.7 | Db maj → F min → Ab maj | No | Loudest last, hard stop |
| 12 | TIMETABLE | 8:15 | 143.6 | D min, narrows to D pedal | No | Stomp, dark |
| 13 | ZERO DAY | 11:14 | 136 → 143.6 | F min → Bb → C | No | Loudest, dark, hard stop |
| 14 | ARTIFICIAL INSTRUMENTS | 14:22 | 143.6 | F Aeolian → Db toggle | No | Sub-bass coda, hard stop |

**Album totals:** 145.3 minutes (8,720 seconds). Average track length 10:23. Shortest: OFFLINE (5:33). Longest: ARTIFICIAL INSTRUMENTS (14:22).

---

## Tempo: one pulse, with three exceptions

- **The album's pulse is 143.6 BPM.** Seven of fourteen tracks run at 143.6 for all or part of their length (HOW TO LOVE, MONASTERY, USER & MACHINE, ANGER MANAGEMENT, TIMETABLE's second half, ZERO DAY's final 3:14, ARTIFICIAL INSTRUMENTS). Five more run at 136.0. Together, 136 and 143.6 cover twelve of fourteen tracks.
- **The three exceptions are the album's landmarks.** GHOST RIOTS is the fastest track at 184.6 BPM — the album's speed peak, sitting at track 9, just past the middle. GEOMETRY OF BELIEF is the slowest at 107.7 BPM — the album's slow point, at track 11. DIAGNOSTIC OVERLOAD opens the album at 129.2 BPM, the only track in that range.
- **Tempo moves are steps and arches, not ramps.** TIMETABLE steps 136 → 143.6 at 3:00. ZERO DAY steps 136 → 143.6 at 8:00 — and 143.6 is exactly ARTIFICIAL INSTRUMENTS' tempo, so the penultimate track hands off its tempo to the closer. DECEPTIVE PERCEPTIONS and ANGER MANAGEMENT breathe in arches (faster → slower → faster). LYRICAL DOOM steps up in three gears (103 → 129 → 136). GHOST RIOTS arches ~179 → ~192 → ~173. No track does a smooth gradual accelerando except ARTIFICIAL INSTRUMENTS' finale.
- **Every track is grid-locked.** Downbeat spacing is constant within each track (allowing for the steps above). The pulse never dissolves into rubato or free time — except ARTIFICIAL INSTRUMENTS' breakdown, the one place on the album where the grid breaks apart.

## Harmony: flat-side minor, and the third that won't decide

- **The album lives in flat-side minor keys.** Counting every 30-second key window across all fourteen tracks, the most common readings are F minor (67 windows), G# minor (38), C# major (35), D# minor (28), C# minor (26), D minor (24). Every track is in a flat-side minor key or its relative major. No sharp-side keys appear anywhere except D minor (TIMETABLE) and a stretch of E minor inside DECEPTIVE PERCEPTIONS.
- **F minor is the album's home.** It is the home key (or the key tracks return to) in DIAGNOSTIC OVERLOAD, OFFLINE, LYRICAL DOOM, GEOMETRY OF BELIEF's middle, ZERO DAY, and ARTIFICIAL INSTRUMENTS. Eb minor opens the album (tracks 01, 02, 07). Db/C# is the second home (tracks 03, 04, 11, 14). G# minor carries the middle of the album (tracks 08, 09, 10).
- **There are no cadences on this album.** No V–i resolution, no leading tones functioning as leading tones, no secondary dominants — in any of the fourteen tracks. Tension never comes from functional harmony. It comes from the devices below.
- **The signature device is the third-toggle.** On a static root, the major and minor thirds alternate or coexist, so the mode itself is unstable. It appears in ARTIFICIAL INSTRUMENTS (Db root, third flips on a ~13-second cycle), MONASTERY (C# root, flips every 30 seconds for the last five minutes), DIAGNOSTIC OVERLOAD's opening (Eb), DIGITAL HOUSE OF CARDS' back half, and ZERO DAY as a simultaneous mixture rather than a clean alternation. Five tracks, one device, different roots.
- **The second device is the root move.** Whole-step lifts and drops (DIAGNOSTIC OVERLOAD Eb → F; DIGITAL HOUSE OF CARDS Eb → C#; LYRICAL DOOM F → Eb → F), a semitone slip across a valley (USER & MACHINE Eb → D), and flat-side migration where each new center was already audible before the move (ZERO DAY F → Bb → C).
- **The third device is drifting inside one collection.** GEOMETRY OF BELIEF never leaves its seven notes (Db major / F natural minor) — it just moves the tonic across them (Db → F minor → Ab major). GHOST RIOTS rotates G# minor / E major / B major, all the same seven notes. DECEPTIVE PERCEPTIONS oscillates E minor and its relative major G. A naive key detector reports these as modulations. They are not. One collection, several homes.
- **The fourth device is narrowing to a pedal.** TIMETABLE starts with a full D-minor pitch set and strips everything but the tonic until the chroma reads D at 1.00 — pure tonic, nothing else. ZERO DAY's centers narrow the same way. The harmony evaporates and leaves the root standing alone.

## Form: long arcs, valleys that buy endings

- **Every track is a long arc, not a verse-chorus song.** Sections run 5 to 12 per track, built from level, key, and timbre moving together. The common shapes are: two rise→peak→annihilation arches (ARTIFICIAL INSTRUMENTS), staircases (TIMETABLE), plateaus with one climb (ZERO DAY, OFFLINE), and a single unbroken body (GHOST RIOTS, seven minutes with no detected break).
- **The valley is the album's favorite structural move.** A deep quiet passage placed right before the loudest arrival — the hole buys the slam. GEOMETRY OF BELIEF's deepest dip (−19.8 dB) sits five seconds before its loudest passage. ZERO DAY's deepest valley (7:25–8:00) buys its loudest ending. DECEPTIVE PERCEPTIONS hides its loudest window inside its quietest section (a 22.1 dB swing in fifteen seconds). ANGER MANAGEMENT discharges its whole 14 dB range in a single five-second step at the midpoint. TIMETABLE cuts 19.5 dB inside its own finale and climbs straight back.
- **Every track ends louder than it opens.** The opening-to-closing level change ranges from +5.2 dB (GEOMETRY OF BELIEF) to +40.4 dB (DIGITAL HOUSE OF CARDS, from a near-silent cold open). No track fades out. No track winds down. Thirteen of fourteen end with a hard stop at volume; the one exception is GHOST RIOTS, which dims out over ten seconds — the album's only soft ending, and it lands at track 9, the fastest track, as if the speed itself needed the gentle landing.
- **The endings fall into three families.** (1) The stomp: loud, then stop — most tracks. (2) The dark coda: ARTIFICIAL INSTRUMENTS ends on ninety-five seconds of sub-bass sine and a staged lowpass shutdown; TIMETABLE and ZERO DAY end loud *and* dark at once. (3) The dim-out: GHOST RIOTS only.

## Dynamics and loudness: pressed against the ceiling

- **Dynamic range runs 10.7 to 28.1 dB per track** (working range, excluding single-window artifacts). Narrowest: GEOMETRY OF BELIEF at 10.7 dB — sustained pressure with pothole dips, no silence anywhere. Widest: TIMETABLE at 28.1 dB, then DECEPTIVE PERCEPTIONS at 24.9 dB. Most tracks sit between 13 and 19 dB.
- **The loudest master on the album is TIMETABLE** (overall RMS −6.9 dB), followed by ARTIFICIAL INSTRUMENTS (−9.6 dB) and DECEPTIVE PERCEPTIONS (−9.9 dB). **The quietest is USER & MACHINE** (overall RMS −21.6 dB) — a much quieter master than anything else here, and the only track whose overall level sits below −15 dB by a wide margin. It is the album's quiet outlier.
- **The limiter is an instrument.** Peak levels reach 0.0 dBFS in most tracks without clipping — ARTIFICIAL INSTRUMENTS sits pinned at 0 dBFS about 47% of the time, TIMETABLE in half its windows, LYRICAL DOOM in nearly every 30-second block. Loudness is managed by the limiter, not crushed past it.
- **The quietest moments are structural, not accidental.** DIGITAL HOUSE OF CARDS opens at −49.1 dB. TIMETABLE opens at −30.5 dB. DECEPTIVE PERCEPTIONS opens at −28.7 dB. USER & MACHINE's valley hits −30.0 dB. These are cold opens and abyss valleys, placed deliberately — and every one of them is followed by a climb that exceeds everything before it.

## Timbre: bright valleys, dark endings

- **The album inverts the usual loud/bright pairing.** The quiet sections are the bright ones (MONASTERY's valley runs at ~3,449 Hz centroid; GEOMETRY OF BELIEF's valley is its brightest stretch), and the loud endings are the dark ones (centroid collapsing to 1,287 Hz in ZERO DAY's finale, 749 Hz in TIMETABLE's final window, 618 Hz in DIGITAL HOUSE OF CARDS' close). Emptiness reads as thin and bright; pressure reads as dark.
- **Brightest track: MONASTERY** (mean centroid 3,412 Hz). **Darkest: DIAGNOSTIC OVERLOAD** (mean centroid 1,937 Hz). The rest sit between 2,200 and 3,250 Hz.
- **Darkness marks the hinges.** Wherever the structure turns — a valley entry, a finale, a key move — the spectrum closes down. TIMETABLE's two darkest windows sit exactly on its valley entry and its final window. ZERO DAY's two dark pockets sit on its hinge and its valley. This is consistent enough across the album to be a device, not a coincidence.
- **The bass is the lead instrument.** In ARTIFICIAL INSTRUMENTS the bass carries the melody (roots → walking arpeggio → pedal → single sine tone) and the sub-bass glides like an 808 line. Across the album, the generator profiles mark the bass as sub-driven in nearly every track. The low end is where the musical information lives.
- **The mix is near-mono in the one track measured deeply** (ARTIFICIAL INSTRUMENTS: left/right correlation 0.85–0.99), with stereo width reserved for noise. The other tracks were not measured for stereo width — do not assume it.

## The voice: present for three tracks, then gone

- **Tracks 01–03 are the album's vocal tracks.** DIAGNOSTIC OVERLOAD carries refrains ("Doesn't it feel like a version of the same question"). DIGITAL HOUSE OF CARDS repeats "I didn't get the breaks" six times inside its collapse valley. HOW TO LOVE's voice asks its question for seven minutes and leaves at 8:17 — the last 87 seconds, the loudest passage in the track, are instrumental.
- **Tracks 04–14 are instrumental.** Eleven tracks, no confirmed vocals. The transcription tool invented fluent pseudo-lyrics for most of them (see Honest Limits), but the reliability checks fail every time: repetition ratios near 1.00, identical log-probabilities stamped across segments, single "lines" spanning 60–140 seconds. None of that text is lyrics.
- **Two tracks are unconfirmed, not settled.** DECEPTIVE PERCEPTIONS' transcript is coherent in its opening chorus and degrades into word salad — it may contain real vocals under the hallucination, and a VAD-gated re-transcription is needed before calling it. ANGER MANAGEMENT's transcript slipped past the reliability guard but shows identical log-probabilities across nine of ten segments and contains the words "Jacob" and "user" — almost certainly hallucinated. Treat both as instrumental until a better pass says otherwise.
- **The album-level meaning of this is structural, not just factual.** The voice exists only in the opening three tracks. After HOW TO LOVE's voice leaves, it never comes back. The remaining eleven tracks answer in sound. That is the album's arc: a question asked in words, then pursued without them.

## How the tracks relate to each other

- **The opening triptych (01–03) is the album's thesis in miniature.** DIAGNOSTIC OVERLOAD diagnoses and then becomes the condition. DIGITAL HOUSE OF CARDS collapses and rebuilds louder. HOW TO LOVE asks in major, turns minor at the valley, and ends loud and voiceless. Each one establishes a device the rest of the album will reuse.
- **The middle (04–08) is the laboratory.** MONASTERY takes the third-toggle and holds it for five minutes. OFFLINE takes a single static tonic and refuses to arrive. LYRICAL DOOM takes the title's dare in reverse — "lyrical" with no lyrics, "doom" that accelerates. USER & MACHINE relocates the drop by a semitone. DECEPTIVE PERCEPTIONS, the longest track, is the album's thesis about deception itself: every signal in it lies about itself.
- **Track 9 is the peak.** GHOST RIOTS is the fastest track (184.6 BPM), the only one with a soft ending, and the only track built as a single unbroken body. It is the album's energy maximum and its gentlest landing, both at once.
- **Tracks 10–11 are the slow turn.** ANGER MANAGEMENT flips minor to major at its midpoint cliff. GEOMETRY OF BELIEF is the slowest track, the narrowest dynamic range, and a tribute to heavy bass-music artists (Virus Syndicate, Virtual Riot, Riot Ten, Excision, Subtronics, Sudden Death) — the album's one stated influence, and it fits: a bright, loud, grid-locked bass track that stays at pressure for twelve minutes.
- **The closing pair (13–14) is a handoff.** ZERO DAY steps its tempo up to 143.6 BPM in its final three minutes — exactly ARTIFICIAL INSTRUMENTS' tempo. ARTIFICIAL INSTRUMENTS then takes that tempo and closes the album with the sub-bass coda. The album ends on F, where it began, but at maximum volume in the dark instead of at a diagnosis.

## What defines this sound — the short version

If you had to rebuild this album's sound from a list, it would be:

1. **143.6 BPM, grid-locked, four-on-the-floor feel** (136 as the second gear; steps between them, not ramps).
2. **Flat-side minor keys** — F minor first, then Eb minor, Db/C#, G# minor. No sharp-side keys, no cadences, no V–i.
3. **The third-toggle**: a static root with major and minor thirds alternating or coexisting. Tension from ambiguity, not from chord movement.
4. **Root moves by whole step and semitone**, and tonic drift inside a single seven-note collection.
5. **Harmonic narrowing**: strip a full pitch set down to a single pedal tone by the end.
6. **Valley-then-louder**: the deepest quiet passage immediately before the loudest arrival. The hole buys the slam.
7. **Bright valleys, dark endings**: quiet reads bright, loud reads dark. Darkness marks structural turns.
8. **No fades, no resolution**: every track ends louder than it opens, most with a hard stop at full volume. Endings are stomps or dark codas, never decrescendos.
9. **Sub-bass as lead instrument**, limiter pinned at 0 dBFS without clipping, near-mono mix.
10. **Long-form arcs, 5–14 minutes**, built from a small number of sections (5–12 per track) rather than verse-chorus repetition.
11. **A voice that appears only at the start** (tracks 01–03) and then leaves the instruments to finish the argument.

---

## How the creator side should use this profile

The combined album style profile (`style_profiles/internalism_album.json`) aggregates all fourteen per-track profiles into one generator-ready document. Use it like this:

- **Start from the album profile, not a single track.** The per-track profiles are the variations; the album profile is the sound. A new track generated from the album profile should be recognizable as INTERNALISM, not as a clone of one song.
- **Pick a tempo from the album's range, defaulting to 143.6.** Use 136 for a slower, heavier feel; 107.7 or 184.6 only when the track is meant to be a landmark (the slowest or fastest thing in a set).
- **Pick a home key from the flat-side palette** (F minor, Eb minor, Db major/minor, G# minor, D minor). Do not introduce a sharp-side key or a functional cadence — the album has neither.
- **Choose one signature device per track, not all of them.** The album's variety comes from each track committing to one device: a third-toggle *or* a root migration *or* a narrowing pedal *or* a tempo step. Stacking all of them in one track is not how this album works.
- **Structure with a valley before the climax.** Place the deepest quiet passage immediately before the loudest arrival. End louder than you started, with a hard stop — no fade, no decrescendo.
- **Darken the ending.** Let the centroid fall as the level peaks. The loudest moment should also be among the darkest.
- **Vocals are a placement decision, not a default.** On this album the voice appears only in the opening sequence and then leaves. If a new track has vocals, consider placing it early in a sequence, or treat the vocal track as a distinct voice against an instrumental set.
- **Use the per-track templates for section structure.** Each `*_template.json` gives a section-by-section map (fractions of runtime, keys, energy) for one track. The album profile gives the sound; the templates give the shapes. Combine them: album sound + one track's shape = a new track in the family.

### What the creator side cannot do yet (honest gaps)

- **Drum patterns are mostly unverified.** Only ARTIFICIAL INSTRUMENTS had the deep passes that establish kick pattern, hat subdivisions, and polyrhythm. For the other thirteen tracks, the profiles mark drums as assumed or unknown — do not treat "four-on-the-floor" as measured fact outside track 14.
- **No stems exist.** Everything is inferred from stereo mixes. Exact synth design, bass voicing, and sound selection are reconstructions, not observations.
- **No lyrics are available for tracks 04–14.** Do not generate lyrics from the transcripts — they are hallucinated. The only usable vocal material is in tracks 01–03, and even there the word timings are unreliable.

---

## Honest limits

- **Key estimates are correlation-based** (Krumhansl on 30-second windows). They are strongest where confidence is high and chroma agrees, and weakest exactly where the harmony is most interesting — the third-ambiguous regions, where the detector flips major/minor on a static root. The "modulations" reported by naive key reads in GEOMETRY OF BELIEF, GHOST RIOTS, and DECEPTIVE PERCEPTIONS are relabelings of a single collection, not key changes; the per-track reports document this in each case.
- **Tempo is grid-verified but subdivision-ambiguous.** The bar grid pins the tempo, but whether the intended felt pulse is the stated BPM, half-time, or double-time cannot be settled from bar onsets alone. GEOMETRY OF BELIEF's 107.7 vs 143.6 and GHOST RIOTS' 184.6 vs the per-minute estimator's lower readings are the two places this matters most.
- **Section boundaries are interpretive.** The segment detector returned few boundaries per track (typically 3–10); most section lines in the per-track reports are drawn where level, key, and timbre move together, not from detector output. They are the best-supported readings, not ground truth.
- **The transcription tool hallucinates lyrics on instrumentals.** Whisper (tiny model) produced fluent English for nearly every instrumental track. The reliability flags (repetition ratio, log-probability, no-speech probability) catch most of it, but ANGER MANAGEMENT's hallucination slipped past the guard — so even a "reliable" flag is not proof. No transcript text for tracks 04–14 should be quoted as lyrics. Tracks 01–03's vocal material is real but its timestamps are unreliable.
- **Intent is inferred, not known.** "The hole buys the slam," "arrival-by-impact," "the voice leaves" — these are readings of structure, not quotes from the artist. The structure supports them; the artist's intent is his to confirm or correct.

---

## Feeding this into NotebookLM

**What to upload:** Start with this file (`INTERNALISM.md`). Then add the fourteen per-track reports (`reports/<TRACK_NAME>.md`) for depth, and the combined album style profile (`style_profiles/internalism_album.json`) if you want NotebookLM to reason about the generator settings. The raw feature JSONs are optional — they are the measurements behind the reports, useful if you want NotebookLM to double-check a number, but the reports already carry the findings.

**Suggested first prompts once the sources are loaded:**
- "Summarize what defines this album's sound in five bullet points."
- "Compare the opening three tracks to the rest of the album — what changes after track 3?"
- "What are the recurring harmonic devices across the album, and which track uses each one most clearly?"
- "Describe the album's arc from track 1 to track 14 — how does it start, peak, and end?"
- "Generate a study guide for this album's production techniques."
- "If I wanted to make a fifteenth track in this sound, what tempo, key, and structure should I use?"

**What NotebookLM can do well with this set:** audio overviews (a spoken summary of the album's sound), study guides, timelines of the album's arc, comparison tables between tracks, and brainstorming new material from the combined profile. **What it cannot do:** verify the measurements (it only has the reports, not the audio), transcribe or analyze new audio, or confirm the vocal verdicts — those rest on the analysis pipeline's reliability flags, documented above.

---

*Synthesized from the fourteen per-track reports and the raw feature/transcript JSONs in `~/workspace/music-utility/analyses/`. Album source: BandLab, INTERNALISM by YOLO SNIPES, released November 1, 2026. Analysis run November 6, 2026.*
