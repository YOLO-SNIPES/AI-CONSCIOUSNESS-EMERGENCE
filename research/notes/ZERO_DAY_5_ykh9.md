# ZERO DAY — Final Synthesis Report
YOLO SNIPES · analyzed 2026-11-06 · track 13 of INTERNALISM · 11:14.4 (674.4 s)

## The thesis

**This track is a countdown that detonates at zero instead of resolving.** It states a home key, walks it flat-side down the circle — F to Bb to C — steps its tempo up a gear at 8:00, and then does the one thing a track is supposed to never do: it ends at its loudest. The quietest sustained passage in the piece (7:25–8:00, down to −23.7 dB) buys the loudest ending (−9.1 dB RMS in the final window), and while the level peaks the timbre goes dark — centroid collapsing to 1,287 Hz, zero-crossing rate hitting the track floor. The last key reading returns to F minor, the key the track started in, but the return lands at maximum volume in near-darkness, so it reads as arrival-by-impact, not resolution. Where ARTIFICIAL INSTRUMENTS (track 14) ends on a sub-bass sine in the dark, ZERO DAY ends on a stomp in the dark. Same darkness, opposite volume.

## Overview (what it actually is)

- **Tempo:** 136.0 BPM for the first 8:00, then a step up to 143.6 BPM for the final 3:14 — a step, not a ramp. Cross-checked against the beat grid (see Rhythm). Note the number: 143.6 is exactly ARTIFICIAL INSTRUMENTS' global tempo, so the penultimate track ends at the closing track's tempo.
- **Harmony:** F natural minor home (F G Ab Bb C Db Eb), but the center migrates: F (0:00–3:30) → Bb (3:30–7:25) → C (7:25–11:14), with a tentative return to F minor in the final 30-second window. The Krumhansl read flips major/minor on a static root in every region — the same third-ambiguity trap as ARTIFICIAL INSTRUMENTS, but here the 10-second chroma shows both thirds present at once rather than a clean alternating cycle, so the honest reading is modal mixture on a static root, not a proven toggle.
- **Vocals:** none. This is an instrumental. (The transcription pass produced fluent pseudo-lyric English across the whole track, but it failed every reliability check — repetition ratio 0.974, average logprob −0.64, mean no-speech probability 0.55 — and the file itself flags `has_vocals: false`, `vocals_reliable: false`, with an explicit note not to present the output as lyrics. No transcript text is quoted anywhere in this report, because none of it is evidence of anything sung.)
- **Structure:** 9 sections built from the 7 suggested segment boundaries plus RMS/key breaks. The shape is a long plateau, a climb, a valley, and a final climb that never comes back down: the track's dynamic range is spent in one direction, upward, and the ending is the maximum.

## Form: plateau, climb, valley, no way back down

The 9 sections (suggested boundaries at 0:00, 3:08, 3:21, 7:25, 8:00, 10:33; internal breaks at 0:30, 6:00, 9:30 inferred from 30-second RMS means and key changes):

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:30 | Intro — cold open at −27.9 dB, the quietest window in the track; level builds to ~−17 dB by 0:30 |
| 2 | 0:30–3:08 | First statement — F center, long level plateau (mean −17.0 dB); key read flips F min → F maj at 2:00 |
| 3 | 3:08–3:21 | Hinge pocket — 13 s dip; centroid collapses to 1,178 Hz at 3:10, RMS falls to −23.0 dB at 3:20 |
| 4 | 3:21–6:00 | Bb statement — center moves to Bb; plateau continues (~−16 to −17 dB), brightest timbre in the track (centroid 3,544 Hz at 4:40) |
| 5 | 6:00–7:25 | Climb — 30 s means rise −14.6 → −13.3 → −13.2 dB; peak −0.5 dB at 7:10, the loudest peak in the track |
| 6 | 7:25–8:00 | Valley — deepest sustained passage (mean −21.0 dB, min −23.7 dB at 7:40); centroid 1,454–2,295 Hz; the tempo step lands at its end |
| 7 | 8:00–9:30 | Rebuild at 143.6 — tempo steps up, center moves to C minor; RMS mean −15.2 dB and climbing |
| 8 | 9:30–10:33 | Final climb — 30 s means −14.2 → −13.6 dB; no dips back to the valley |
| 9 | 10:33–11:14 | Finale — loudest section (mean −12.1 dB, track-max −9.1 dB RMS at 11:05); centroid darkens 2,706 → 1,287 Hz across the section; hard stop at maximum, no fade |

The logic, stated plainly: **the track spends its first six minutes refusing to escalate, climbs for 85 seconds, takes its deepest valley, and then climbs for the remaining three minutes without ever coming back down.** The valley at 7:25 is not a breakdown in the middle of a peak — it is the last quiet thing in the track, placed exactly where a normal track would put its final build, and everything after it is louder than everything before it.

## Rhythm: a verified grid, and nothing else claimed

- The `beat_times_s` are **downbeats (bar starts), not beats** — same correction as ARTIFICIAL INSTRUMENTS. Mean spacing 1.759 s before 8:00 implies 136.4 BPM at 4 beats/bar (matches the reported 136.0); mean spacing 1.695 s after 8:00 implies 141.6 BPM (within ~1.4% of the reported 143.6 — tracker tolerance, not a contradiction).
- Cross-check: the file reports `n_beats` 1549 against 388 beat-times — a ratio of 4.0, confirming one beat-time per bar. And 480 s at 136 BPM (1,088 beats) plus 194 s at 143.6 BPM (~465 beats) predicts ~1,553 beats against the reported 1,549. The tempo step at 8:00 is real, and it is a step: the per-minute readout is flat 136.0 for eight consecutive minutes, then flat 143.6 for the remaining four. There is no accelerando.
- **What the data does not support:** no onset, drum, or pattern data exists in the features JSON, so no claim is made here about four-on-the-floor, backbeat, hats, swing, or polyrhythm. The grid is verified; the drum programming behind it is not observable from this data. (ARTIFICIAL INSTRUMENTS could make those claims from its deeper passes; this track's analysis cannot, and the gap is stated rather than filled.)

## Harmony: three centers, each smuggled in before the move

- **0:00–3:30: F.** Chroma mean: F 0.66, C 0.50, E 0.44, Ab 0.39. Krumhansl: F min (0:00–2:00, confidence 0.61–0.85) → F maj (2:00–3:00, 0.69–0.73) → F min (3:00–3:30, 0.72). The flip is the third-ambiguity signature: in the F-min period Ab (0.39) beats A (0.33), but E (0.44, the major 7th / leading tone of F major) beats Eb (0.33) at the same time. Both thirds are present in the 10-second chroma in both periods, so this is mixture on a static F root, not the clean ~13 s major/minor alternation found in ARTIFICIAL INSTRUMENTS. Do not generate a toggle cycle from this track; generate an ambiguous third.
- **3:30–7:25: Bb.** Chroma mean: Bb 0.60–0.72, F 0.52–0.59, Eb 0.43–0.47. Krumhansl: Bb min (3:30–5:30, 0.54–0.80) → Bb maj (5:30–7:00, 0.73–0.74), with Eb-min readings at 4:30 (0.77) and 6:30 (0.58) — Eb minor is the iv chord of Bb minor, so those read as chord moments inside the Bb region, not new keys. Note the smuggling: Bb was already the third-strongest chroma pitch (0.38–0.45) in the F sections before it became the center.
- **7:25–11:14: C.** Chroma mean: C 0.57–0.68, Ab 0.39–0.43, F 0.38–0.44. Krumhansl: C min (7:30–9:30 and 10:00–11:00, 0.65–0.82) with a single C maj flip at 9:30 (0.70) — Ab (0.43) still beats A (0.26) in that window, so the major reading is weak and the region is best read as C minor with third ambiguity throughout. Again the next center was pre-announced: C was 0.34–0.44 in the Bb sections.
- **Final window (11:00–11:14): F min, confidence 0.745.** The home key returns in the last key window — but chroma in that window is nearly tied (C 0.49, F 0.47), so treat the return as tentative. Even taken at face value, it is a return at maximum volume in the darkest timbre of the ending, which is arrival-by-impact, not resolution. No leading tones, no V–i cadences anywhere in the track.

## Timbre: bright middle, dark pockets, dark loud ending

- The track lives bright: spectral centroid mean 2,788 Hz, typically 2,500–3,500 Hz, rolloff mean 5,812 Hz, ZCR mean 0.1135. Brightest window 3,544 Hz at 4:40 (ZCR 0.2004, the track maximum — the noisiest, most present moment sits in the middle of the Bb plateau, not at a climax).
- Two dark pockets puncture it. At 3:10–3:15 (the hinge): centroid 1,178 Hz, bandwidth 1,545 Hz, rolloff 2,373 Hz, ZCR 0.0397 — the narrowest, darkest window in the track, and the only sub-1,500 Hz centroid outside the ending. At 7:25–8:00 (the valley): centroid 1,454–2,295 Hz, bandwidth 1,670–2,250 Hz. Darkness marks the structural hinges: the track goes dark exactly where it changes direction.
- The ending inverts the usual loud/bright pairing: across 10:40–11:10 the centroid falls 2,706 → 2,102 → 1,728 → 1,442 → 1,287 Hz while RMS rises to the track maximum (−9.1 dB at 11:05), and ZCR hits the track floor (0.0243 at 11:05, 0.035 at 11:10). **Loudest and darkest at once.** MFCC1 spans −256.97 (the 3:10 hinge) to −27.31 (6:30, the climb) — the widest timbral swing in the track is between a hinge and a climb, not between intro and finale.
- Limits of the timbre read: no stereo, flatness, or harmonic/inharmonic data exists in the features JSON, so no claims are made about mono/stereo width, noise-burst texture, or synthesis method. Those would need a timbre pass this analysis did not include.

## Dynamics: 18.9 dB spent in one direction

Overall RMS −15.3 dB, dynamic range 18.9 dB (quietest window −27.9 dB at 0:00, loudest −9.1 dB at 11:05) — slightly wider than ARTIFICIAL INSTRUMENTS' 17.6 dB, and shaped the opposite way:

- The intro is the floor: 0:00–0:30 averages −21.4 dB, and the first window (−27.9 dB) is the single quietest moment in the track. The track starts near-silence and never returns to it.
- The long middle is a plateau, not a build: 30-second means sit between −16.1 and −17.2 dB for over five minutes (0:30–6:00), with local dips to −23.0 dB at 3:20 (the hinge) that recover immediately. Pressure is held flat, not raised.
- The climb (6:00–7:25) is the only sustained rise in the first half, and it is immediately punished by the valley: apex region peaks at −0.5 dB (7:10) → valley floor −23.7 dB (7:40), a 23.2 dB peak-to-RMS swing across thirty seconds. That is the single most violent gesture in the piece, and it is a cliff into silence, not a drop into a groove.
- The second half never looks back: after the valley, 30-second means climb monotonically in practice (−17.7 → −15.6 → −15.8 → −14.2 → −13.6 dB from 8:00 to 10:30), and the finale (10:33–11:14, mean −12.1 dB) is the loudest sustained section. The dynamic range is spent getting to the end, and the end keeps all of it.

## The ending (its own section, because it breaks the album's rule)

ARTIFICIAL INSTRUMENTS ends on 95 seconds of near-sine sub-bass darkness at −7.8 dB and a hard stop. ZERO DAY ends the opposite way and the same way at once:

1. **10:33** — the finale begins; RMS mean jumps to −12.1 dB, the loudest section of the track.
2. **10:40–11:05** — level peaks (−10.1 dB at 10:40, −10.4 dB at 10:50, −9.1 dB at 11:05) while the centroid falls below 1,500 Hz and ZCR bottoms out at 0.0243. The ending gets louder *and* darker simultaneously.
3. **11:14.4** — hard stop at the maximum. The final 5-second window is the loudest in the track (−9.1 dB RMS, peak −2.2 dB): a stomp, not a fade. No reverb tail is observable in the data, no resolution (the tentative F-min return arrives at full volume), no decrescendo.

The ending is an impact, and its placement is the point: the countdown reaches zero and the track is at its loudest exactly when it stops.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild, and only ones the data supports:

1. **Third-ambiguous static-root vamp.** Hold one root; let major and minor thirds coexist (F: Ab 0.39 vs A 0.33 with E 0.44 vs Eb 0.33 in the same windows). Tension from ambiguity, not functional motion. Note the difference from ARTIFICIAL INSTRUMENTS: no clean alternation cycle is resolvable here — do not generate a toggle, generate mixture.
2. **Flat-side key migration by smuggled centers.** F → Bb (3:30) → C (7:30). Each new root is already a top-3 chroma pitch in the previous region before it becomes the center. The move feels inevitable because the destination was audible before the move happened.
3. **Tempo step at the valley exit.** 136.0 → 143.6 BPM as a single step at 8:00, coinciding with the end of the deepest valley and the start of the final climb — no ramp, no accelerando. The step *is* the structural marker. (And 143.6 is the closing track's tempo: the handoff is built into the number.)
4. **Valley-then-louder.** The deepest sustained valley (7:25–8:00, mean −21.0 dB, min −23.7 dB) sits immediately before the final climb, and the track never returns to that level. Rule: place the quietest passage right before the point of no return, and make everything after it louder than everything before it.
5. **Loud-dark ending.** Peak level (−9.1 dB RMS) simultaneous with collapsing brightness (centroid 1,287 Hz, ZCR 0.0243) and a hard stop at the maximum. Loudness and darkness together, no fade — the opposite of a bright climax, and the opposite of ARTIFICIAL INSTRUMENTS' quiet dark coda.

## Honest limits

- **Coarse segmentation.** The structure pass suggested only 7 boundaries (0:00, 3:08, 3:21, 7:25, 8:00, 10:33, 11:14), so sections 1/2, 4/5, and 7/8 are split on 30-second RMS means and key changes, not on detector boundaries. The 9-section form is a reading of the dynamics, not a detected segmentation — the boundaries at 0:30, 6:00, and 9:30 are approximate to ±15 s.
- **No stems, no drum data, no stereo data.** Everything is inferred from the stereo mix's summary features. Drum pattern, backbeat, hats, swing, stereo width, and synthesis method are unobservable from this features JSON and are not claimed anywhere above. A rhythm/timbre pass with onsets and channel data would be needed to say anything about them.
- **Key estimates are correlation-based** (Krumhansl, 30 s windows, confidence 0.54–0.85) — solid on the stable centers (F 0.85 at 1:00, C min 0.82 at 7:30), weakest exactly where the harmony is most interesting (the third-ambiguous regions, and the final F-min window at 0.745 on nearly tied chroma). The Bb-min/Bb-maj and C-min/C-maj flips are read as third ambiguity on a static root, not modulation; the Eb-min windows are read as iv-chord moments, not key changes. All three readings could be revised by a chord-level pass.
- **The F-min return in the final window is tentative.** Chroma there is C 0.49 vs F 0.47 — essentially tied. The "bookend" reading is attractive and consistent with the album position (track 13 returning home before track 14 leaves it), but the data barely supports it. Do not build on it as fact.
- **Instrumental verdict rests on the transcript's own failure flags** (has_vocals false, vocals_reliable false, repetition 0.974, mean no-speech probability 0.55), not on a VAD-filtered second pass — no such pass was run for this track. The hallucinated text is fluent and thematically on-brand, which is exactly why it is dangerous to quote: none of it is evidence of sung words.
- **Intent is inferred, not known.** "Countdown," "detonation," "arrival-by-impact" — these are readings of structure, not quotes from you. The structure supports them; your intent is yours to confirm or correct.

---

*Features + transcript JSONs condensed into this report. Raw feature data: `~/workspace/music-utility/analyses/13_ZERO_DAY.features.json`, `~/workspace/music-utility/analyses/13_ZERO_DAY.transcript.json`.*
