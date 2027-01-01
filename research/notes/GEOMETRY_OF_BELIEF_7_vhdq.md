# GEOMETRY OF BELIEF — Final Synthesis Report
YOLO SNIPES · analyzed 2026-11-06 · 12:23.0 (743.1 s) · track 11 of INTERNALISM

## The thesis

**This track never leaves home — it just keeps deciding home is somewhere else.** The entire 12:23 sits inside a single pitch collection (Db major / F natural minor), and the harmony's whole drama is a slow drift of tonicization: it opens in Db major, settles into F minor for the long middle, and closes in Ab major. Nothing modulates. Nothing resolves, either — the track ends at full volume on the relative major, loudest at the last bar, with a hole punched in the floor right before the final slam. Where ARTIFICIAL INSTRUMENTS ends in sub-bass darkness and a hard cut to silence, GEOMETRY OF BELIEF ends the opposite way: a deep dip at 11:40 (−19.8 dB, the quietest window in the track) and then the loudest sustained passage in the piece, straight into a hard stop. The geometry of the title is literal — one shape, three corners, and the last corner is the loudest.

Context, not data: the album page describes this track as "A tribute to Virus Syndicate, Virtual Riot, Riot Ten, Excision, Subtronics & Sudden Death" — heavy bass-music artists. Everything below is what the measured data supports; the tribute framing fits the sound (a bright, loud, grid-locked bass-music track that stays at pressure for twelve minutes), but no claim about the track itself rests on it.

## Overview (what it actually is)

- **Tempo:** 107.7 BPM, verified against the bar grid. The 333 detected onsets are spaced a near-constant 2.236 s apart — exactly one 4-beat bar at 107.7 BPM (2.228 s) — and that spacing does not change anywhere in the track. The per-minute estimator reported 143.6 BPM for the first three minutes and 107.7 after, but the bar spacing is identical on both sides of that line (2.23 s at 0–80 s, 2.25 s at 80–180 s, 2.25 s at 180–400 s, 2.22 s at 400–743 s), so there is no tempo change at 3:00 — the 143.6 is a 4:3 detection artifact (143.6 / 107.7 = 1.333), not a musical event. Rock-stable the whole track: no accelerando, no drift.
- **Harmony:** one collection, three tonics. Db major (C# major in the detector's spelling) for 0:00–3:00, F natural minor for 5:00–8:40, Ab major (G# major) for 9:00–12:23, with a churny transitional stretch at 3:00–5:00 where the detector cycles through the collection's labels at low confidence (0.64–0.72). All four readings — C# maj, F min, G# maj, A# min — are the same seven pitch classes (Db Eb F Gb Ab Bb C); the Krumhansl flips are relative-major/minor relabelings, not modulations. No leading tones, no V–i cadences are observable in the data; tension comes from the tonic drifting, not from functional motion.
- **Vocals:** none. This is an instrumental. The transcription pass returned `has_vocals=False` with `vocals_reliable=False`, a repetition ratio of 1.00, average log-probability −0.55, and mean no-speech probability 0.50 — the transcriber's own note flags it as likely music hallucination, and the output gives itself away: identical average log-probabilities repeated verbatim across whole blocks of segments (−0.727, then −0.531, then −0.467…), and single short "lines" stretched across 60–100 s spans (e.g. one segment covering 3.4–69.1 s). No transcript text is quoted anywhere in this report, because none of it is lyrics.
- **Structure:** 6 sections, built from the RMS curve, the key_30s readings, and the chroma_10s tonicization — the segment detector itself found only a few boundaries (32.9, 298.5, 300.9, 312.8, 696.4, 705.1 s), so the section lines below are drawn where the level, the key reading, and the dominant pitch class all move together. The shape is one long arch with the peak at the end: a Db-major opening, the loudest stretch at 3:00–5:00, a long bright valley in the middle, a rebuild, and a finale that is the loudest thing in the track.

## Form: one collection, three corners, loudest last

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:33 | Intro — RMS mean −14.9 dB, a dip to −19.6 dB at 0:15, centroid 2,933 Hz |
| 2 | 0:33–3:00 | Opening statement — Db major (C# maj, confidence 0.80–0.93, the highest in the track), RMS mean −12.2 dB, building; minute 2 (2:00–3:00) is the loudest minute of the opening at −11.2 dB |
| 3 | 3:00–5:00 | Peak A — the loudest stretch before the finale: RMS mean −11.7 dB, track-maximum 5 s RMS −9.1 dB at 4:50, track-maximum peak −0.8 dB at 3:15; keys churn (F min 0.667, D# maj 0.722, A# min 0.662) at the lowest confidences in the track |
| 4 | 5:00–8:40 | Valley — the quietest sustained stretch (5:00–6:00 mean −16.1 dB), F minor stable (confidence up to 0.828), F chroma dominant at 0.67–0.71; deep dips cluster at 5:45–6:30 (−17.0 to −17.7 dB); brightest timbre in the track (centroid mean 3,449 Hz) |
| 5 | 8:40–11:36 | Rebuild — G# minor (9:00, 9:30), RMS mean −14.1 dB; dips at 9:00–9:05 (−17.1, −17.9 dB) and 10:40 (−19.0 dB) keep the floor unstable; G# chroma rising (0.66) |
| 6 | 11:36–12:23 | Finale — boundary at 696.4/705.1 s: the deepest dip in the track, −19.8 dB at 11:40, then the loudest sustained passage in the piece, 11:45–12:23 at −9.3 to −10.9 dB (mean ≈ −10.0 dB); G# major, centroid collapses to 1,606 Hz in the final window; hard stop at 12:23.0, no fade |

The logic, stated plainly: **the loudest sustained passage is the last 38 seconds, and the quietest single window in the track sits five seconds before it.** A normal track would put its peak in the middle and spend the ending coming down. This one spends eleven minutes earning a hole at 11:40 and then fills it with the loudest thing it has. The 3:00–5:00 peak is not the climax — it's the first corner of the triangle. The finale is the third.

## Rhythm: a grid that never wavers, and nothing else the data can prove

- The bar grid is the one hard rhythmic fact: 333 onsets, mean spacing 2.236 s, min 2.03 s, max 2.42 s, median 2.23 s. At 107.7 BPM that is a 4-beat bar, giving ≈1,332 beats over 743 s — the features JSON's `n_beats` field (1,329) agrees, which confirms the detected onsets are bar lines (downbeats), not beats. Any beat grid derived from them as if they were beats is wrong by a factor of four.
- No tempo drift, no half-time switch, no accelerando anywhere: the bar spacing in the first minute and the last minute is the same to within 0.01 s.
- What the data cannot say: kick pattern, snare/backbeat placement, hat subdivisions, swing. Those live below the bar level, and the features JSON has no onset-level drum information. The track is grid-locked at the bar level and the level curve shows no arrhythmic breakdown like ARTIFICIAL INSTRUMENTS' 2:45–3:15 — the pulse, at bar resolution, never dissolves. Anything more specific about the drums would be invention.

## Harmony: a tonic that drifts instead of modulating

- 0:00–3:00: Db major. Key_30s reads G# maj (0.863) at 0:00, then C# maj at 0:30–2:30 with confidence 0.801–0.925 — the most confident stretch in the track. Chroma aggregate: C# 0.57, G# 0.51, F# 0.44 — the Db-major collection with its fifth (Ab) strongly present.
- 3:00–5:00: the churn. F min (0.667) at 3:00, D# maj (0.722) at 3:30, A# min (0.662, 0.643) at 4:00–4:30. All four are the same collection; the detector is relabeling the same pitch classes as the tonicization loosens. Chroma: D# 0.48, C# 0.47, F 0.47, A# 0.44 — no single pitch class dominates. This is the least tonally settled stretch, and it coincides with the loudest stretch before the finale.
- 5:00–9:00: F natural minor, stable. Key_30s reads F min for nine consecutive windows (5:00–8:30, confidence 0.604–0.828). Chroma: F dominates at 0.67 (5:00–6:40) and 0.71 (6:40–8:40) — the strongest single pitch-class dominance anywhere in the track. The valley is harmonically the most settled section: F minor, held.
- 9:00–12:23: Ab major. G# min (0.748, 0.633) at 9:00–9:30, then G# maj (0.647–0.761) at 10:00–11:30, G# min once more (0.651) at 12:00. Chroma: G# 0.66 (8:40–10:00), 0.77 (10:00–11:40), 0.79 (11:40–12:23) — the tonicization completes as the track gets loudest. The final key reading flips maj→min at 12:00, but G# chroma stays at 0.79, so this is the detector's relative-label wobble on a static Ab, not a new event.
- The trap, stated for the record: a naive reading of key_30s says this track modulates C# maj → F min → D# maj → A# min → F min → G# min → G# maj. It does not. Every one of those labels is the Db-major collection. The honest description is tonicization drift inside one collection, Db → F → Ab, and the E-vs-F chroma check confirms there is no third-toggle vamp here (unlike ARTIFICIAL INSTRUMENTS): F holds 0.67–0.71 through the whole middle while E (the minor third over a Db root) never rises above 0.44. The ambiguity is which note is home, not whether the third is major or minor.

## Timbre: bright, loud, and it stays bright until the last five seconds

- Overall: centroid mean 3,245 Hz (range 1,606–4,054 Hz), bandwidth mean 2,860 Hz, rolloff mean 6,575 Hz (max 8,025 Hz at 8:55), zero-crossing rate mean 0.12 (max 0.239 at 9:05). This is a bright track all the way through — the centroid never drops below 2,000 Hz except in the final window.
- The valley is the brightest part: 5:00–11:36 runs centroid 3,449–3,468 Hz with ZCR means of 0.153–0.154 (vs 0.112–0.113 in the opening and peak). When the level drops, the sound gets thinner and noisier, not darker — emptiness reads as brightness here, the same inversion ARTIFICIAL INSTRUMENTS showed in its valleys.
- The finale darkens in stages: centroid mean 2,514 Hz over 11:36–12:23 (vs 3,468 Hz in the section before), ZCR falls to 0.073, and the final 5 s window (12:20) collapses to centroid 1,606 Hz, rolloff 3,855 Hz, ZCR 0.033 — the lowest values in the track. The last window's MFCC frame is also anomalous (MFCC1 −164.2, MFCC2 101.0, against typical −35 to −70 / 30–65), consistent with an abrupt timbral break in the final seconds. What exactly changes is not resolvable from the features — only that it changes, hard, at the very end.
- No sub-bass coda, no lowpass execution: unlike ARTIFICIAL INSTRUMENTS, which ends with 95 seconds of near-sine sub and a staged filter sweep, this track's ending is a loudness event, not a timbral one. The brightness only gives way in the last five seconds, and the track stops before any coda can form.
- Peak level: the loudest single 5 s window peaks at −0.8 dB (3:15), so the master runs essentially at full scale in the peaks without the features showing clipping.

## Dynamics: sustained pressure, not cliffs

10.7 dB of dynamic range (5 s RMS from −9.1 dB at 4:50 to −19.8 dB at 11:40), overall RMS −12.9 dB. That is far narrower than ARTIFICIAL INSTRUMENTS' 17.6 dB — this track does not do cliffs. It does something else: it refuses to establish a floor.

- 24 of 148 five-second windows sit at or below −16 dB, and 12 windows reach −17 dB or below. The dips are scattered across the whole track — 0:15 (−19.6), 5:45–6:30 (five windows, −17.0 to −17.7), 7:45 (−18.3), 9:00–9:05 (−17.1, −17.9), 10:40 (−19.0), 11:40 (−19.8) — so the level keeps getting pulled out from under you, but never to silence: the quietest window in the track is −19.8 dB, not the −29 dB abyss of the other track. There is no silence in this piece. The dips are holes, not voids.
- The dips cluster where the structure turns: 10:40 (−19.0) sits just before the finale boundary at 11:36, and 11:40 (−19.8) is the finale's own doorway. The pattern is consistent enough to be a device: a deep dip immediately before a structural arrival.
- The single biggest swing is the finale's doorway: −19.8 dB at 11:40 → −9.3 dB at 11:45, a 10.5 dB jump inside one 5 s step. It is the only swing in the track that approaches the violence of ARTIFICIAL INSTRUMENTS' 17.6 dB cliff — and it is the last thing the track does.
- The valley (5:00–6:00, mean −16.1 dB) is the only sustained quiet stretch; everywhere else the level recovers within a window or two. The track's dynamic shape is therefore not an arch but a plateau with potholes: loud, loud, loud, hole, loud — and the last loud is the loudest.

## The ending (its own section, because it inverts the album's other ending)

Two steps, then a stop:

1. **11:40** — the deepest dip in the track (−19.8 dB RMS, the only window below −19 dB after the 0:15 intro dip). Five seconds of near-withdrawal.
2. **11:45–12:23** — the loudest sustained passage in the track: seven consecutive windows at −9.3 to −10.9 dB (mean ≈ −10.0 dB), minute 12:00–12:23 averaging −9.9 dB. No other 35-second stretch in the track sustains that level.
3. **12:20** — the final window darkens hard (centroid 1,606 Hz, rolloff 3,855 Hz, ZCR 0.033, anomalous MFCC frame) — the only timbral collapse in the piece, and it happens in the last five seconds.
4. **12:23.0** — hard stop. The final 5 s window sits at −9.3 dB RMS. A stomp, not a fade — same as ARTIFICIAL INSTRUMENTS' ending in manner, opposite in material: this one stops at full volume on Ab major; that one stopped on a sub-bass sine on VII.

No fade, no resolution (the final key reading is G# min at 12:00, the chroma says Ab major — the track ends on the collection's major tonic's minor shadow, ambiguous to the last window). The ending is a slam with a dark flash in its final second.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild, and only the ones the data supports:

1. **One-collection tonicization drift.** Hold a single seven-note collection (Db major / F natural minor) for the whole track and move the tonic across it: Db → F minor → Ab major. No chord changes out of the collection, no modulation, no functional cadences. Tension from the tonic drifting, not from harmony moving. (And note the trap: a naive key detector reports this as five modulations. It is one collection with three tonics.)
2. **The hole before the slam.** Place the deepest dip in the track immediately before the loudest sustained passage — here −19.8 dB at 11:40, then −9.3 dB at 11:45, a 10.5 dB jump in one step. The dip is the device; the slam only reads because the hole precedes it.
3. **Loud ending, no coda.** End at full volume: the final ~38 seconds are the loudest sustained passage in the track, and the track stops at −9.3 dB with no fade and no comedown section. The climax is the last thing that happens.
4. **Bright valley.** Make the quietest section the brightest: the 5:00–8:40 valley runs centroid ~3,449 Hz and ZCR ~0.153 while sitting at −15 to −16 dB. Emptiness reads as thin and noisy, not dark. Darkness is reserved for the final five seconds.
5. **Pothole dynamics.** Scatter deep single-window dips (−17 dB or below, 12 of them) across the whole track rather than building one big cliff. The floor never establishes itself; the level keeps getting pulled out and recovering within a window or two. Dips cluster at structural turns (10:40 before the finale, 5:45–6:30 inside the valley).

## Honest limits

- **No stems.** Everything is inferred from the stereo mix. Drum programming, bass design, and sound selection are reconstructed from spectral and level behavior, not observed — and at bar resolution only. Kick pattern, backbeat, and hats cannot be determined from this data at all.
- **Key estimates are correlation-based** (Krumhansl) — and here they are systematically misleading in a specific way: all five distinct key labels in the track are the same pitch collection, so the detector's "modulations" are relabelings. The tonicization drift (Db → F → Ab) is supported independently by the chroma_10s aggregates (C# 0.57 early, F 0.67–0.71 mid, G# 0.66–0.79 late), which is why it is stated with confidence; the exact moment of each handoff is not resolvable to better than a 30 s window.
- **Tempo is grid-verified but subdivision-ambiguous.** The bar interval (2.236 s) pins the grid at 107.7 BPM in 4/4, and the per-minute estimator's 143.6 BPM reading for the first three minutes is a 4:3 artifact against a constant bar spacing. But whether the intended felt pulse is 107.7, half-time 53.9, or the 143.6 the detector first reported cannot be settled from bar onsets alone — it needs beat-level onsets or the producer's word.
- **Section boundaries are interpretive.** The segment detector found only six boundaries (32.9, 298.5, 300.9, 312.8, 696.4, 705.1 s). The six sections above are drawn where RMS, key_30s, and chroma_10s move together; the 3:00, 5:00, and 8:40 lines are the best-supported readings of those three signals, not detector outputs.
- **Intent is inferred, not known.** "Hole before the slam," "pothole dynamics," "the last corner is the loudest" — these are readings of structure, not quotes from you. The structure supports them; your intent is yours to confirm or correct.
- **The transcript is hallucination, not lyrics.** The transcriber failed its own reliability checks (repetition 1.00, mean no-speech probability 0.50) and its output shows copy-paste log-probability blocks and 60–100 s segments carrying single short lines. Treat the track as instrumental. The transcription pipeline needs VAD-gating by default or it will invent lyrics for every instrumental you feed it — the same failure ARTIFICIAL INSTRUMENTS exposed.

---

*Synthesized from the features and transcript JSONs for track 11 (`~/workspace/music-utility/analyses/11_GEOMETRY_OF_BELIEF.*`). Raw feature data: `~/workspace/music-utility/analyses/`.*
