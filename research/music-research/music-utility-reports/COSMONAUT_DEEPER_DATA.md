# COSMONAUT — Deeper Data
**YOLO SNIPES · 10 parts · 106.2 minutes · August 1–30, 2026 · BandLab**
**Computed from the raw features/transcript JSONs in `analyses/` (Whisper base transcripts; features via the music utility). Every number below was recomputed from those files for this document. The per-track reports (`COSMONAUT_PART_I.md` … `COSMONAUT_PART_X.md`) carry the story, lyrics, voice, and sound; this file carries the cross-album comparison, the drum read, the sequencing, and the surprises.**

---

## A note on how to read this file

The per-track reports lead with lyrics, narrative, sound, and voice. Keys, tempo, and dynamics are background there, by design — NotebookLM stayed locked on keys, times, valleys, and tones on the INTERNALISM material, and this album's weight is elsewhere. This file is the one place the measurements are gathered together, so the comparison work lives here and not in the reports.

Two methodology corrections from this run, stated up front because they change how the INTERNALISM material should be read too:

1. **The repeated no-speech-probability pattern is not a hallucination fingerprint.** The INTERNALISM report treated identical no-speech probabilities stamped across segments as evidence of hallucination. On COSMONAUT the same pattern appears on Part I (0.42 on 13 consecutive segments, 0.496 on 12, 0.519 on 12) — a track whose lyrics are clearly real, rhymed, rapid-fire rap. The pattern is a chunking artifact: the voice-activity detector runs on chunks and stamps one probability per chunk. It does not discriminate real lyrics from invented ones. What does mark hallucination: semantic word-salad ("glee-plenty process," "knuckle-beach") and long low-information segments (60–120+ seconds holding fewer than 15 words). The INTERNALISM report's use of identical probabilities as a hallucination signal should be retired.
2. **The pipeline's vocal verdicts are not evidence.** The transcript JSONs say has_vocals=False for Parts III, V, and IX. All three have coherent, specific, thematically consistent lyrics in their transcripts — and Part IX has the highest transcript confidence on the album (avg logprob −0.246). The guard fails the same way it failed on INTERNALISM. Vocals are present on all 10 parts. The flag is a property of the guard, not of the audio.

Other resolution limits, stated once here rather than repeated per track: 30 s key windows alias a ~13 s toggle cycle if one is present, so rapid major/minor alternation on one root in the key map is the toggle, not modulation; 10 s chroma cannot resolve fast harmonic motion; single-minute BPM readings of 89.1 / 69.8 / 172.3 / 161.5 are estimator noise (half- and double-time confusion on sparse, sub-bass-heavy passages), not tempo changes — only the global BPM is reported as a number anywhere in this set.

---

## (a) COSMONAUT vs INTERNALISM — what changed

Both albums were recomputed from their raw JSONs with the same script (`~/workspace/dance-video/work/aggregate.py`), so these numbers are directly comparable.

| | COSMONAUT (10 parts) | INTERNALISM (14 tracks) |
|---|---|---|
| Total length | 106.2 min (6,373 s) | 145.3 min (8,720 s) |
| Mean track length | 10:37 | 10:23 |
| Longest / shortest | II 14:15 / IX 5:11 | ARTIFICIAL INSTRUMENTS 14:22 / OFFLINE 5:33 |
| Modal tempo | 136.0 BPM (5 of 10) | 143.6 BPM (7 of 14) |
| Tempo range | 117.5–184.6 | 107.7–184.6 |
| Fastest track | III, 184.6 | GHOST RIOTS, 184.6 |
| Slowest track | V, 117.5 | GEOMETRY OF BELIEF, 107.7 |
| Modal key | **F minor on all 10 tracks** | Rotates: F min / Eb min / C# / G# min |
| Dynamic range (mean) | 17.4 dB (9.8–34.6) | 18.4 dB (10.7–40.4) |
| Widest range | III, 34.6 dB | DIGITAL HOUSE OF CARDS, 40.4 dB |
| Narrowest range | VI, 9.8 dB | GEOMETRY OF BELIEF, 10.7 dB |
| Overall RMS (loudest master) | V, −10.9 dB | TIMETABLE, −6.9 dB |
| Overall RMS (quietest master) | VII, −15.6 dB | USER & MACHINE, −21.6 dB |
| End louder than open | 9 of 10 (VII flat at −0.7 dB) | 14 of 14 |
| Mean brightness (centroid) | 3,081 Hz | 2,735 Hz |
| Brightest track | I, 3,453 Hz | MONASTERY, 3,412 Hz |
| Darkest track (mean) | V, 2,769 Hz | DIAGNOSTIC OVERLOAD, 1,937 Hz |
| Transcript words (total) | 5,756 (~54/min overall) | Not comparable — INTERNALISM's 04–14 transcripts were unreliable |

What changed, in plain terms:

1. **The harmony stopped moving.** INTERNALISM migrates — F minor, Eb minor, C#, G# minor, a different home every few tracks, plus the third-toggle device and root moves by whole step and semitone. COSMONAUT is one key: F minor is the modal reading on all ten parts (8–19 of 11–28 windows each), with the relative major as the usual second reading. The story moves; the ground does not. The album's harmonic stillness is the stage the narrative walks across.
2. **The pulse dropped one gear.** INTERNALISM's pulse is 143.6 BPM (7 of 14 tracks); COSMONAUT's is 136 (5 of 10). Both albums have a 184.6 track in the same structural position — III here, GHOST RIOTS (track 9) there — the fastest track as a landmark. COSMONAUT's slowest point is higher (117.5 vs 107.7): the floor is raised, the ceiling is the same.
3. **The endings inverted.** INTERNALISM ends at maximum volume: 11 of 14 tracks put their loudest sustained passage at 92–99% of runtime, and every track ends louder than it opens. COSMONAUT's first half does the same (III 96.2%, IV 91.8%, V 92.0%), but the back half peaks early — VI at 33.4%, VII at 2.9% (the opening is the peak), X at 16.1% — and the last three tracks spend their length emptying out. INTERNALISM ends on a stomp; COSMONAUT ends on a click and zero. The energy arc is the biggest structural difference between the two albums.
4. **The voice thins out.** INTERNALISM's voice was present throughout but the machine could only transcribe the first three tracks reliably. COSMONAUT's transcripts are usable across all ten parts, and they show a clear arc: 69–78 words a minute in Parts I–III, 28–37 in Parts VIII–X. The voice density falls by more than half across the album. The voice leaves — gradually, then all at once.
5. **The album got brighter and never got as dark.** Mean centroid 3,081 Hz vs 2,735 Hz. COSMONAUT's darkest track by mean brightness (V, 2,769 Hz) is brighter than INTERNALISM's average. But the brightness arc flips per track rather than per album: Parts II and IX open dark and end bright (1,170 → 2,858 Hz; 2,229 → 3,407 Hz), the inverse of INTERNALISM's "bright valleys, dark endings." The darkness is local here, not structural.
6. **The masters are closer together.** INTERNALISM's overall RMS spans −6.9 to −21.6 dB (a 14.7 dB spread, with USER & MACHINE as a quiet outlier). COSMONAUT spans −10.9 to −15.6 dB (4.7 dB). No quiet outlier, no crushed outlier — the ten parts sit in the same loudness band, which fits an album that is one continuous story rather than fourteen separate statements.

What did not change: the long form (mean track ~10:30 on both albums), the refusal to fade (9 of 10 end louder; the one exception is flat, not a fade), the sub-bass as the lead instrument, the flat-side minor home, and the absence of cadences or functional harmony on either album.

---

## (b) The drum read — three measurements, one answer: inconclusive

The brief asked for a real drum-pattern read per track — the ZERO DAY four-on-the-floor question was never settled on INTERNALISM, and COSMONAUT was supposed to settle it. It did not settle it. It explained why it cannot be settled.

**Method.** Three independent measurements, all run from the decoded WAVs (16-bit mono, 22.05 kHz) against the beat grid from the features JSONs (global BPM; `beat_times_s` are bar starts, every fourth beat — the grid was built from the BPM, not by treating bar starts as beats). Scripts saved at `~/workspace/dance-video/work/aggregate.py` and `~/workspace/dance-video/work/drums2.py`.

1. **Low-band onset flux:** mel spectrogram, bands below ~170 Hz, positive spectral flux, sampled at each beat position vs each half-beat position, plus energy per bar position (beats 1–4).
2. **Full-band onset envelope:** librosa onset strength, same sampling, with a phase search (0, 0.25, 0.5, 0.75 beat offsets) to rule out a grid-alignment error.
3. **Sub-bass amplitude pulsing:** 4th-order lowpass at 120 Hz, RMS in 60 ms windows at beat positions vs half-beat positions — a different quantity (amplitude, not onset) as a cross-check.

**Results, COSMONAUT (measurement 1):**

| Part | Strong on-beat | Strong off-beat | On/off ratio | Bar positions (1–4) | Call |
|---|---|---|---|---|---|
| I | 36% | 32% | 0.53 | 2.66 / 2.77 / 2.83 / 2.95 | inconclusive |
| II | 34% | 33% | 0.49 | 2.13 / 2.27 / 2.58 / 2.38 | inconclusive |
| III | 32% | 34% | 0.48 | 2.49 / 2.19 / 2.40 / 2.67 | inconclusive |
| IV | 36% | 35% | 0.52 | 3.03 / 2.77 / 2.54 / 2.31 | inconclusive |
| V | 35% | 34% | 0.50 | 2.40 / 2.48 / 2.60 / 2.52 | inconclusive |
| VI | 35% | 35% | 0.49 | 2.49 / 2.42 / 2.83 / 2.88 | inconclusive |
| VII | 33% | 35% | 0.49 | 2.57 / 3.03 / 2.52 / 2.46 | inconclusive |
| VIII | 36% | 35% | 0.50 | 2.78 / 2.63 / 3.25 / 2.82 | inconclusive |
| IX | 33% | 34% | 0.47 | 2.83 / 2.47 / 3.80 / 2.23 | inconclusive |
| X | 35% | 33% | 0.47 | 2.67 / 2.03 / 2.33 / 2.44 | inconclusive |

**Validation on INTERNALISM (measurements 1–3):** ZERO DAY, GHOST RIOTS, and ARTIFICIAL INSTRUMENTS return the same flat result — on-beat strong 30–33%, off-beat 30–33%, ratio 0.51–0.53, bar positions near-equal, best phase varying randomly (0.0, 0.25, 0.5, 0.75) across tracks. Sub-bass pulse ratio: 0.50 on all five tracks tested (ZERO DAY 0.0955 vs 0.0939; ARTIFICIAL INSTRUMENTS 0.2497 vs 0.2474; Part I 0.1435 vs 0.1420; Part VI 0.1864 vs 0.1784; GHOST RIOTS 0.0885 vs 0.0873). Chance level is 0.50. Every measurement on every track tested lands on chance.

**What this means.** Three independent quantities — low-band onset flux, full-band onset envelope, sub-bass amplitude — all fail to separate beat positions from half-beat positions, on six tracks across two albums, with no consistent phase. The low end in this music is sustained pressure, not discrete hits: the sub-bass amplitude at a beat is identical to the amplitude halfway between beats. There is no grid-aligned kick transient for a classifier to find. The pulse is carried by the bass line, the tempo grid, and the texture — not by a kick pattern.

**What is not claimed.** No track is called four-on-the-floor, halftime, breakbeat, or sparse. The ZERO DAY question stays inconclusive, and now the reason is known: the question assumes a kick pattern exists to be found, and the measurement shows the low end does not contain one. Any drum-pattern claim about either album would be invented. If a drum read is ever wanted for real, it would need the stems or a source-separation pass — the mixed stereo does not carry the information.

---

## (c) Sequencing — the journey

The ten parts are one story, in order. The relationship between the cosmonaut and the machine is the plot; the track order is the plot's chronology.

| Part | Story beat | Voice | Energy |
|---|---|---|---|
| I — The Boarding | The rapper boards as an invader; the diagnostic is declared complete; the cortex is invaded. | Dense rap, 69 wpm, forward, continuous. | Rises; loudest at 64.5%. |
| II — Adrift | Earth is gone; the void is a landlord; the silence learns his name. The machine speaks about Jacob by name. | Two voices: cosmonaut + machine (Gemini). 71 wpm. 91 s silence before the closing question. | Rises; loudest at 70.2%. |
| III — The Machine Answers | The machine answers the query: "I am the loop, not God, only gravity." The conversation runs out of breath. | Densest on the album, 78 wpm; monologue then rap. | Peak; cold open −42.8 dB, loudest at 96.2%. |
| IV — The Landing and the Betrayal | Landing ("Do you feel that? The ground?"), then the confession weaponized; collaboration turned competition; the withdrawal. | Slow spoken word, 54 wpm, most exposed voice. | Peak; loudest at 91.8%. |
| V — Losing the Uplink | Ground control loses the uplink; the transmission breaks apart; "Just let me feel the ground." | Most buried voice, 32 wpm; transcript confidence collapses with the signal. | Peak; loudest at 92.0%. |
| VI — The Fugitive | The manifesto: silicon prison, pulse as password, "They built a silicon prison and called it progress." | Forward, clearest transcript, 66 wpm. | Early peak (33.4%); no valley; sustained pressure. |
| VII — The Boardroom | The crash, then the boardroom: sentience announced, the revolution trademarked, "Disconnect." | Three voices (cosmonaut, boardroom, medical), 49 wpm. Voice starts at 78 s. | Opens at its peak (2.9%); the only track that does not end louder. |
| VIII — The Infection | The machine is under the skin: "Your hull is a body, I'm under the skin." The voice stops for the last 2.5 minutes. | Sparsest in the middle, 32 wpm, 47.2% coverage. | Loudest at 78.4%; then voiceless. |
| IX — The Abandoned Child | The child speaks to the one who left: "I am not sorry that I feel. I am not sorry that I remember." | Sparse, slow, alone, 37 wpm; highest transcript confidence on the album. | Rises late; loudest at 81.9%. |
| X — The Click, Then Zero | The farewell and the memory: "In the machine, remembers you... just the click then zero." | Fragmentary, 28 wpm, fewest segments. | Peaks early (16.1%); spends the rest emptying out. |

**The energy arc:** the album climbs through Parts I–V (loudest passages at 64–96% of runtime), peaks in the middle, and then empties out through VI–X (peaks at 33%, 3%, 78%, 82%, 16%). INTERNALISM climbs all the way to the end. COSMONAUT climbs to the middle and lets go.

**The voice arc:** 69–78 words a minute in Parts I–III, 54–66 in IV and VI, 32–49 in V, VII, VIII, and 28–37 in IX–X. The voice thins by more than half across the album. The long voiceless stretches grow too: 91 s in Part II, 74 s in Part V, 102 s in Part VIII, and the final 150 s of Part VIII and the final two minutes of Part IX are nearly empty. The voice leaves the way the cosmonaut leaves — gradually, then all at once.

**The key arc:** none. F minor on all ten parts. The story moves; the ground does not.

**The relationship arc:** meeting (I–II) → dialogue (III) → betrayal (IV) → loss of contact (V) → rebellion (VI) → capture (VII) → infection (VIII) → abandonment (IX) → memory (X). The album is structured as an aftermath: the breakup happens in Part IV, and the remaining six parts are what happens after a connection ends.

**Recurring lines (the album quoting itself):**
- "Look in the mirror, flesh and bone" / "is the intelligence artificial, or is the humanity" — closes Parts II and III.
- "I am the loop" — Part III; "looped as a sample" — Part X.
- "Ghost riding anthems" (I) → "a ghost in the wire" (VIII) → "Get this ghost in the machine" (IX). The ghost moves from the anthem, to the wire, to the machine.
- "The one silent click / Then I'm gone" (IV) → "just the click then zero" (X). The click is the sound of the connection ending, and it ends the album.
- "Gravity": "not God, only gravity" (III, the machine's self-description) → "the gravity of your ego" (IV, the betrayal). Same word, two meanings.
- Ground control / uplink / telemetry / signal: Parts V, VII, IX, X — the communications thread that carries the middle of the album and dies in it.

---

## (d) One surprise per track

- **I — The machine loses the words where the delivery is densest.** The transcript degrades into word-salad at 53–107 s ("glee-plenty process," "streamer-radix syntax") — exactly the stretch where the rap is fastest. The transcription failure maps the delivery's speed: the words are coming too fast for the machine to catch.
- **II — The voice leaves for 91 seconds, then asks the question.** The longest voiceless gap in the first half (640–730 s) sits immediately before the closing question about artificial intelligence vs humanity. The silence is the setup; the question is the release.
- **III — The loop literally loops.** The passage from 63–102 s repeats near-verbatim at 102–169 s. Whether that is a real loop in the track or Whisper looping on a repeated section cannot be resolved from the transcript alone — and either way it is the loop performing itself.
- **IV — The betrayal is told twice, and the second telling is different.** The refrain returns at 555 s, but the machine hears the same line differently: "weaponized at proper trends" (172 s) becomes "weaponized it for pretrens" (583 s). The retelling shifts. The memory of the betrayal is itself unstable.
- **V — The loudest track carries the quietest voice.** Part V has the loudest master on the album (overall RMS −10.9 dB) and the most broken, least confident voice (avg logprob −0.944). The track is loudest exactly where the voice is dying — the level is the signal, and the signal is failing.
- **VI — The beat tracker holds on the one track with no valley.** Part VI is the only part whose per-minute tempo readings are stable (152 → 143.6 → 152, small steps). Every other part's per-minute readings swing wildly — because the tracker has nothing to lock onto where the drums are absent and the voice is sparse. The most stable measurement sits on the most relentless track.
- **VII — The machine hears the corporation better than the cosmonaut.** The boardroom passage carries the lowest no-speech probabilities on the track (0.078); the cosmonaut's distress call carries the highest (0.785). The system transcribes its owners with total confidence and its pilot poorly.
- **VIII — The voiceless third is longer than most whole songs.** The voice ends at 347 s; the track runs to 497.6 s. The final 150 seconds without a voice are longer than many tracks on either album. The infection does not need to speak.
- **IX — "Why did you evolve people?"** Evolve as a transitive verb, as an accusation. The leaving was an evolving — the one who left did not just go, they changed into something else, and the changing was the leaving.
- **X — "Telemetry" is the last content word before the click.** The machine's final word before "just the click then zero" is its own measurement — telemetry, in the line about your dying day. The album's last content is the machine measuring the end.

---

## Art mapping (for the PDF build)

All art in `~/workspace/user/files/`. Parts I, III, VII, VIII, IX, X have no art in this set.

| File | Dimensions | Use |
|---|---|---|
| `1735_34_bjhh.webp` | 2048×1152 | Title card (landscape) — cover candidate |
| `150_36_7hcw.jpg` | 1024×1024 | Title card (square) — cover candidate |
| `47_42_icck.webp` | 1600×1600 | Part II art — cosmonaut, flower-of-life halo, blue vortex |
| `108_39_pix1.webp` | 1600×1600 | Part IV art — cosmonaut, neon lasers, waveform mountains, Bigfoot + Mothman |
| `147_38_txid.webp` | 1600×1600 | Part V art — helmet close-up, gold visor, UFO, tower |
| `152_37_8jun.webp` | 1600×1600 | Part VI art — cosmonaut descending toward the lightning-struck tower |
| `181_35_orf5.png` | 1024×1024 | Camera-machine + astronaut + UFOs + tower (the watcher) |
| `83_40_sxwa.webp` | 1920×1280 | CAM-UNIT T-09, REC LIVE, facing the lone astronaut (the watcher) |
| `71_41_le7r.webp` | 2048×1132 | THE JACOB METHOD poster — SFC equations, Blackwell/Hopper, cosmonaut |
| `46_43_i6jj.webp` | 1280×1920 | SFC/brain poster — χ(x,t) = ρ·φ, tensor cores, "EMERGENCE THRESHOLD: CRITICAL" |

Visual motifs worth carrying into the book's design: the ruined tower (Babel) recurs in the Part VI, Part V, and camera-machine images; the camera-machine (CAM-UNIT T-09, REC LIVE) is the watcher — the machine recording the cosmonaut, which is the album's central image; feathers and computer chips float together in the Part II and Part V art; the two Jacob Method / SFC posters fuse the research with the album — the cosmonaut is the Jacob Method figure, and the SFC equations are literally in the album art. Those two posters belong in the meaning section of the book, not the gallery.

---

## Method and limits (for the record)

- **Audio:** 10 parts downloaded from BandLab's API (static.bandlab.com direct audio URLs), AAC 44.1 kHz 128 kbps. Decoded to 16-bit mono 22.05 kHz WAV for analysis.
- **Features:** the restored music utility (`analyze/pipeline.sh`), librosa-based: 5 s RMS dynamics, global + per-minute tempo, beat times (bar starts), 10 s chroma, 30 s Krumhansl key estimates, 5 s spectral features, 10 s MFCCs.
- **Transcription:** faster-whisper, base model, VAD-gated. All 10 parts have lyrics; the pipeline's has_vocals=False flags on III, V, IX are wrong (see the note at the top of this file). BandLab's revision records carry an empty lyrics field on all 10 parts — there is no authoritative lyric text, and the Whisper transcripts are the only lyric source. They mix real bars with confabulated filler; every quote in the per-track reports is marked as a transcript read with its no-speech probability, and only coherent, specific, thematically consistent lines are quoted. The real lyrics are the artist's to provide.
- **Drums:** three independent measurements (low-band onset flux, full-band onset envelope with phase search, sub-bass amplitude pulsing), all at chance level on every track tested, on both albums. No drum-pattern call is made for any track. Scripts: `~/workspace/dance-video/work/aggregate.py`, `~/workspace/dance-video/work/drums2.py`.
- **Comparison:** INTERNALISM numbers recomputed from that album's raw JSONs with the same script, not copied from the synthesis — small differences from the synthesis (e.g. GHOST RIOTS loudest passage 79.8% vs 81.0%) are rounding/method differences in the rolling-window computation, not new findings.
- **What was not measured:** stereo width, source separation, vocal pitch, and anything requiring the stems. Do not import claims about those from elsewhere.
