# GHOST RIOTS — Final Synthesis Report
YOLO SNIPES · analyzed 2026-11-06 · 8:46.4 (526.4 s)

## The thesis

**The ghost doesn't arrive — it accumulates.** Where ARTIFICIAL INSTRUMENTS deconstructs the drop, GHOST RIOTS refuses to section itself at all: seven minutes of one continuous body with no detected internal break, growing slowly louder and brighter, until the disturbance finally concentrates into twenty seconds of dark, narrow murk at 7:20 — and inside that murk lands the loudest transient in the entire track. The haunting is not an event. It's a pressure that builds until something stabs through it, and then the track just dims out, back home in G# minor, as if nothing happened.

## Overview (what it actually is)

- **Tempo:** fast, ~185 BPM territory — global estimate 184.6 BPM, verified against the downbeat grid (397 downbeats, median bar 1.30 s, ×4 beats = 184.6). But the tempo is not grid-locked: the downbeat grid itself breathes, ~179 BPM in the first minute, speeding to ~192 BPM around 5:00–7:20, easing to ~173 BPM in the final minute. A broad arch, not a metronome. (Caveat: the per-minute estimator disagrees, reading 117.5 BPM early and rising to 172.3 in the last minute — see Honest Limits. The feel is fast either way; the exact number is estimator-dependent.)
- **Harmony:** G# natural minor home (G# A# B C# D# E F#), read as G# min in 14 of 18 key windows, confidence up to 0.865 at 0:00. The detector flips to E major at 1:30 (0.683) and B major at 2:30 (0.512) — but all three labels are the *same seven notes*. This is modal rotation inside one pitch collection, not modulation. No key ever actually leaves.
- **Vocals:** none. This is an instrumental. (The transcription pass produced fluent pseudo-lyrics anyway — caught by its own reliability flags: repetition ratio 0.968, avg_logprob −0.60, mean no-speech probability 0.55, and identical logprobs copy-pasted across long blocks. Do not quote any of that text as lyrics; it is hallucination.)
- **Structure:** 7 sections, but really one long body. The segmentation pass found only four boundaries in 8:46 — 0:19, 7:20, 7:41, 8:36 — which means the stretch from 0:19 to 7:20 (seven full minutes) has no detected structural break. The track is a single sustained arc with one interruption near the end.

## Form: one body, one interruption, one dim-out

The 7 sections (boundaries from `segments_suggested`, subdivided by RMS and spectral shifts):

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:19 | Intro — quietest and darkest in the track (RMS mean −22.7 dB, floor −25.3 at 0:00; centroid ~1,666 Hz) |
| 2 | 0:19–3:20 | Body I — brightness steps up at ~0:20 (centroid ~2,828 Hz) and stays there; first statement of the groove |
| 3 | 3:20–6:00 | Body II — same plateau, interrupted by drop-outs; deepest mid-track dip −22.7 dB at 3:30 (peak −7.7, a real cut-out, not a fade) |
| 4 | 6:00–7:20 | Climax plateau — loudest sustained section (RMS mean −13.3 dB, loudest RMS −11.5 at 7:10) |
| 5 | 7:20–7:41 | The valley / ghost passage — dark narrow murk (centroid collapses to 1,130 Hz, bandwidth 1,315 Hz) that still contains the track's loudest transient (−0.5 dBFS peak at 7:25) |
| 6 | 7:41–8:36 | Final body — loud return (RMS mean −13.5 dB, −11.6 at 8:25), brightness back to ~2,641 Hz |
| 7 | 8:36–8:46 | Outro dim-out — 10 s spectral collapse (centroid 2,071 → 1,378 Hz, rolloff 4,395 → 2,835 Hz), no hard cut |

The logic, stated plainly: **the loudest sustained material sits at 68–98% of the runtime, not the middle.** The track spends seven minutes getting there and then, after one twenty-second disturbance, simply returns to loud and dims out. There is no second climax, no breakdown valley, no deconstruction — just accumulation, one stab, and a fade of the lights.

## Rhythm: a fast grid that breathes

- Downbeat grid: 397 downbeats over 526.4 s, median bar 1.30 s. At four beats per bar that is 184.6 BPM — the global estimate checks out against the grid, unlike ARTIFICIAL INSTRUMENTS, where the beat times turned out to be downbeats at a third of the tempo. Here the same correction applies (the listed times are bars, not beats; `n_beats` 1,588 = 397 bars × 4), and once applied the numbers agree.
- The tempo arch is the rhythmic story: ~179 BPM (0:00–1:00, median bar 1.34 s) → ~192 BPM (5:00–7:20, median bar 1.25 s) → ~173 BPM (final minute, median bar 1.39 s). Roughly ±6% around the mean. This is not drift or error — the shortening is consistent across 300–440 s and the lengthening across the final minute. The track speeds into its climax plateau and relaxes out of it.
- What the features cannot say: whether the kick is four-on-the-floor, whether there is a backbeat, whether hats swing. There is no onset-pattern or drum-classification data in this pass. Any claim about the drum pattern would be invention. The grid is a fast four-beat bar grid; the pattern inside it is unobserved.

## Harmony: one collection, three labels

- 0:00–1:30: G# minor, high confidence (0.865 at 0:00, 0.629–0.636 through 1:00). Chroma top three: G# 0.53, D# 0.47, E 0.43 — tonic, fifth, and flat-sixth.
- 1:30: detector flips to E major (0.683). Chroma 1:30–3:00 top three: E 0.55, D# 0.47, G# 0.46. E is the bVI of G# minor — the same borrowed-VI lift ARTIFICIAL INSTRUMENTS uses on Db, but here it is a passing label, not a tonicization that sticks.
- 2:30: detector flips to B major (0.512) — the relative major of G# minor. Same notes, brighter label.
- 3:00–8:46: G# minor for the rest, with two low-confidence wobbles: F# minor at 6:30 (0.278 — discount; the lowest confidence in the track) and D# minor at 8:00 (0.467; D# is the minor dominant, v, of G# minor — still inside the family).
- Overall chroma top five: G# 0.551, F# 0.481, E 0.480, D# 0.442, G 0.355. The first four are all G# natural minor; the fifth (G natural, 0.355) sits barely above A# (0.355) and B (0.330) and is most plausibly chroma leakage, not a real pitch.

Negatives, which are the point: no modulation in 8:46. The three "keys" the detector reports — G# min, E maj, B maj — are rotations of one diatonic collection, and the track never leaves it. There is no third-toggle vamp here (no static root alternating major/minor thirds the way ARTIFICIAL INSTRUMENTS does on Db); the ambiguity is modal, not intervallic. And unlike ARTIFICIAL INSTRUMENTS, the tonic is not abandoned: the final key window (8:30) reads G# min at 0.647. The track ends at home.

## Timbre: a bright plateau with two dark islands

One sound-world, held almost unbroken for seven minutes, with two exceptions:

- **The plateau (0:20–7:20, 7:41–8:36):** centroid ~2,800–2,900 Hz, bandwidth ~2,700–3,000 Hz, rolloff ~5,900–6,200 Hz, zero-crossing rate 0.08–0.17 (max 0.1739 at 2:25). Bright, broad, moderately noisy — present and abrasive, but nowhere near ARTIFICIAL INSTRUMENTS' near-white shrapnel (ZCR up to 0.505). The texture is consistent enough that the segmentation pass found nothing to cut on for seven minutes.
- **Dark island 1 — the intro (0:00–0:20):** centroid ~1,666 Hz, rolloff ~3,346 Hz, MFCC1 −281.42 (the most negative in the track — a sparse, low-energy frame). The track starts muffled and opens up at ~0:20.
- **Dark island 2 — the valley (7:20–7:30):** centroid 1,153 Hz at 7:20 and 1,130 Hz at 7:25, bandwidth 1,315–1,653 Hz, rolloff 1,948–2,178 Hz, ZCR 0.035–0.066. The narrowest, darkest, most muffled ten seconds in the track — and MFCC1 −245.01 at 7:20 confirms a sharp timbral break from everything around it. Brightness returns at 7:30 (centroid 2,709 Hz) while the level stays low, so the valley is two-staged: first dark, then bright-but-quiet.
- **The outro (8:36–8:46):** centroid falls 2,071 → 1,659 → 1,378 Hz across the last three windows, rolloff 4,395 → 3,580 → 2,835 Hz, MFCC1 −253.15 at 8:40. A staged spectral dim-out, not a filter slam.

What is not in the data: no band-energy breakdown, so no claims about sub-bass content; no stereo data, so no claims about width or mono-ness. The timbre story here is entirely in the centroid/rolloff/ZCR record, and it says: bright, broad, and steady, twice interrupted by darkness.

## Dynamics: a slow climb with two holes punched in it

13.8 dB of dynamic range (overall RMS −15.7 dB; floor −25.3 at 0:00, ceiling −11.5 RMS at 7:10). The shape is a single slow rise, not arches:

- Intro 0:00–0:20 at −22.7 dB mean — the floor of the track.
- Body I–II (0:20–6:00) at −17.2 to −17.6 dB mean — a long mid-level plateau, but it never settles: dips to −20.9/−20.3/−22.7 dB across 3:20–3:35, to −19.8/−20.2 dB at 5:15–5:20, and scattered −19 dB windows throughout. The plateau is pitted, not flat.
- Climax plateau 6:00–7:20 at −13.3 dB mean — the loudest sustained stretch, ~4 dB above the body. Loudest RMS −11.5 dB at 7:10.
- The valley 7:20–7:41 whips between −19.6, −11.7, −22.2, and −20.8 dB in four consecutive 5 s windows — the most volatile twenty seconds in the track. The −22.2 dB window at 7:30 is the second-deepest dip in the piece, and it sits one window after the track's loudest peak.
- Final body 7:41–8:36 back at −13.5 dB mean, RMS −11.6 at 8:25 — the track re-attains climax level after the disturbance and holds it for nearly a minute.
- Outro 8:36–8:46 at −15.7/−15.8 dB — a ~4 dB pullback, not a cliff.

And the detail worth keeping: the master never clips (loudest peak −0.5 dBFS at 7:25), but that loudest transient lands *inside* the quiet dark valley, not in the loud plateau. The peak and the RMS tell opposite stories at 7:25 — the level is low and something stabs through it. That inversion is the track's sharpest gesture.

## The ending (its own section, because it does the opposite of ARTIFICIAL INSTRUMENTS)

No hard cut, no silence, no execution. Three quiet steps:

1. **8:25** — final RMS peak of the track (−11.6 dB) at 8:25, the last loud moment.
2. **8:36** — the detected boundary: level pulls back ~4 dB and the spectrum starts collapsing.
3. **8:36–8:46** — centroid 2,071 → 1,378 Hz, rolloff 4,395 → 2,835 Hz, MFCC1 −253.15. The lights dim over ten seconds and the track ends at −15.8 dB RMS, in G# minor (0.647), at home.

ARTIFICIAL INSTRUMENTS ends on VII with a stomp and four seconds of silence. GHOST RIOTS ends on its tonic, dimming. The refusal here is quieter: nothing resolves dramatically because nothing ever left.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild:

1. **Modal rotation inside one collection.** Stay in G# natural minor / B major for the whole track and let the *label* rotate (G# min → E maj → B maj) rather than the notes. The detector's flipping is the tell: when a key estimator cycles through relative major/minor/bVI without the chroma changing, you have modal rotation, not modulation. Do not "fix" it by picking one key — the ambiguity is the harmony.
2. **The stab inside the murk.** Put the track's loudest transient (−0.5 dBFS at 7:25) inside its darkest, quietest passage (centroid 1,130 Hz, RMS −22.2 dB a window later), not in the loud section. Peak and RMS telling opposite stories is what makes the moment land — a loud section can't surprise anyone.
3. **Endurance as form.** Seven minutes (0:19–7:20) with no detected structural boundary: one body, one bright plateau, pitted with drop-outs but never actually breaking. The form is the refusal to section. A generator reproducing this should resist inserting breakdowns — the tension is in the *not* breaking.
4. **Tempo arch, not tempo lock.** ~179 BPM → ~192 BPM → ~173 BPM across the track (downbeat medians 1.34 s → 1.25 s → 1.39 s per bar). Speed into the climax plateau, relax out of it. The arch is ±6% — audible as push and release, not as drift.
5. **Two dark islands in a bright plateau.** Centroid ~2,850 Hz for ~7 minutes, interrupted exactly twice: the muffled intro (1,666 Hz) and the 7:20 valley (1,130 Hz). Darkness works here because it is rare — two islands, not a coastline.
6. **Dim-out ending.** Ten seconds, ~4 dB pullback, centroid falling 2,071 → 1,378 Hz, ending on the tonic. The opposite of a hard cut: the track doesn't stop, it recedes.

## Honest limits

- **No stems.** Everything is inferred from the stereo mix. Drum pattern, backbeat, swing, kick layering — all unobserved from these features. The report claims a fast four-beat bar grid, not a drum pattern.
- **Tempo estimators disagree.** Global 184.6 BPM is consistent with the downbeat grid (397 bars × 4 = 1,588 beats), but the per-minute estimator reads 117.5 BPM for the first three minutes, 129.2 through 8:00, and 172.3 in the last minute. The downbeat-derived arch (179 → 192 → 173) is the more trustworthy shape because it comes from the grid itself, but the absolute BPM should be treated as estimator-dependent. A re-analysis with a second tempo estimator would settle it.
- **Key estimates are correlation-based** (Krumhansl) — solid on the stable G# minor reading (14/18 windows, up to 0.865), weakest exactly where the labels flip (F# min at 6:30, confidence 0.278, discounted). The modal-rotation reading is high-confidence because it explains the flipping *and* the chroma: the top pitch classes never change, only the label does.
- **Section boundaries between 0:19 and 7:20 are inferred, not detected.** The segmentation pass found no boundaries there; the Body I / Body II / Climax split rests on RMS means (−17.2 vs −17.6 vs −13.3 dB) and the dip at 3:30. A finer segmentation pass might draw these lines differently.
- **No band-energy or stereo data in this pass.** No sub-bass claims, no width claims — unlike ARTIFICIAL INSTRUMENTS, where both were measurable.
- **Transcription is unreliable by its own flags** (repetition 0.968, avg_logprob −0.60, mean no-speech probability 0.55). Instrumental is the verdict; the generated text is hallucination and is not quoted anywhere in this report. The transcriber needs VAD-gating by default or it will invent lyrics for every instrumental you feed it.

---

*Features + transcript JSONs condensed into this report. Raw feature data: `~/workspace/music-utility/analyses/09_GHOST_RIOTS.features.json`.*
