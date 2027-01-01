# DIGITAL HOUSE OF CARDS — Final Synthesis Report
YOLO SNIPES · INTERNALISM track 02 · analyzed 2026-11-06 · 9:27.0 (567.0 s)

## The thesis

**The title is the form, and the collapse is the climax.** Eb minor holds for four and a half minutes — the longest stable stretch in the track — then the floor gives way at 5:00: a whole-step drop to C# minor, a 31-second valley that bottoms at −24.5 dB, and the voice repeating "I didn't get the breaks" six times inside the wreckage. Then the track does the one thing a house of cards shouldn't do: it rebuilds *louder than before* and ends at its loudest — −8.7 dB RMS and a −1.4 dB peak in the final minute, with the spectrum collapsing into the low end (centroid 618 Hz at 9:15) as if the whole structure is sinking under its own weight. The failure isn't the end of the track. The failure is the loudest thing in it.

## Overview (what it actually is)

- **Tempo:** 136.0 BPM global. The per-minute readings alternate 129.2 and 136.0 (129.2 at 0:00, 1:00, 3:00; 136.0 everywhere from 2:00 onward except 3:00). The downbeat grid settles it: 313 downbeats at a mean interval of 1.769 s, which implies 135.6 BPM for 4-beat bars — 136.0 is the real tempo and the 129.2 readings are estimator wobble (129.2 is also track 01's tempo, which suggests an anchor/default in the estimator rather than a real tempo). The `beat_times_s` are downbeats, not beats (n_beats 1249 ≈ 313 × 4), and the first downbeat doesn't land until 11.19 s.
- **Harmony:** Eb minor for the first ~4:30 (D# min, 0.75–0.82 confidence, 60–270 s), then a whole-step collapse to C# minor at ~5:00 (0.767), then an oscillation between C# minor and G# minor with major-key flashes (C# maj 0.846 at 6:30, 0.722 at 8:00) for the rest of the track. Two keys, one fall, no return.
- **Vocals:** present and central. The transcript flags `has_vocals: true, vocals_reliable: true` (Whisper tiny, English, language probability 0.969, avg logprob −0.462, repetition ratio 0.887 — the highest repetition in the album so far). The voice enters at 7.6 s ("Your ears are full of your eyes go blind") and runs to ~8:21. The lyric is the album's most self-referential: "When the bass becomes a word / When the reverb holds a syllable", "Never had a voice / Until the voltage entered", "A lost thing can be found" (×3), and the collapse refrain "I didn't get the breaks" (×6). As with track 01, word-level timing is not trustworthy (see Honest Limits): several segments sit on a suspiciously regular 2.0 s grid, and one segment spans 181.3–247.8 s (66.5 s for one line).
- **Structure:** 6 sections from the suggested boundaries — near-silence intro, entry, main body, fracture, collapse, rebuild-to-loudest-ending. The shape is a long stable arch, a break, and a rebuild that exceeds the original. The dynamic range figure (40.4 dB) is dominated by the silent first window; excluding it, the working range is 15.8 dB (−24.5 to −8.7 dB).

## Form: hold, fracture, collapse, rebuild louder

The 6 sections (from `segments_suggested`, checked against 5-s RMS means):

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:08 | Near-silence intro — a single 5-s window at −49.1 dB RMS, peak −31.1 dB; the track starts from nothing |
| 2 | 0:08–1:35 | Entry — mean −18.9 dB; vocals from 0:08, centroid climbs to 2600–3178 Hz by 0:35–0:55; first downbeat at 0:11 |
| 3 | 1:35–4:01 | Main body I — mean −14.2 dB; the stable Eb-minor arch, centroid 2400–3100 Hz, loudest early window −10.7 dB at 3:55 |
| 4 | 4:01–4:44 | Fracture — mean −14.9 dB but with a hole: RMS −22.0 dB at 4:10, centroid drops to ~1400 Hz; the structure starts to give |
| 5 | 4:44–5:16 | Collapse — mean −20.5 dB, floor −24.5 dB at 5:05; the key drops to C# minor and the voice repeats "I didn't get the breaks" six times (5:01–5:18) |
| 6 | 5:16–9:27 | Rebuild to loudest ending — mean −14.5 dB over 4+ minutes, climbing to RMS −8.7 dB at 9:20 and peak −1.4 dB at 9:00; the C#/G# oscillation; ends low and loud |

The logic, stated plainly: **the track gives you four and a half minutes of stability specifically so the collapse at 5:00 reads as a structural event, not a breakdown.** The fracture section (4:01–4:44) is the warning — a −22.0 dB hole and a spectral darkening — and the collapse delivers on it. Then the rebuild breaks the normal rule that a track's loudest moment comes before its crisis: here the crisis is at 55% of the runtime and the loudest minute is the last one.

## Rhythm: 136 BPM, verified by the downbeat grid, with a late first downbeat

- 136.0 BPM, verified by the downbeat intervals (313 downbeats, mean 1.769 s → 135.6 BPM for 4-beat bars). The alternating 129.2 per-minute readings are not corroborated by the grid and are treated as estimator wobble.
- The first downbeat lands at 11.19 s — the track takes eleven seconds to establish its grid, against the near-silence of the opening window. The beat grid, once established, is steady: downbeat intervals range 1.67–1.90 s with no drift, no half-time passage, no accelerando in the per-minute data.
- What the feature data does *not* establish: kick pattern, snare/backbeat placement, hat subdivision, and swing. No onset or drum-separation data is in the features JSON, so no claim is made here about four-on-the-floor vs. any other pattern. The 4-beat bar grid is established; everything inside the bar is not.

## Harmony: Eb minor holds, then a whole-step fall into C#/G# oscillation

- 0:00–1:00: Eb major/minor ambiguity on the opening, the same device family as track 01 — D# maj at 0.73–0.74 for the first two windows, flipping to D# min (0.816) at 1:00. Chroma for 0–60 s: Eb 0.57, Bb 0.47, Ab 0.38 — the Eb collection with both thirds in play across windows.
- 1:00–4:30: stable Eb minor. Key reads D# min at 0.75–0.82 for seven consecutive windows (60–240 s; the 270 s window dips to 0.531, the transition). Chroma 120–240 s: Bb 0.55, Eb 0.48–0.51, Gb (F#) 0.45–0.49 — the Eb-natural-minor collection (Eb F Gb Ab Bb Cb Db) with the minor third and fifth dominant.
- ~5:00: whole-step collapse Eb minor → C# minor. Key read C# min (0.767) at 300 s; chroma at 310–320 s shows C# at 0.68–0.81, the strongest single-class reading in the track. The collapse valley and the key change coincide — the harmony falls with the level.
- 5:30–9:27: oscillation between G# minor (330 s: 0.58, 360 s: 0.837, 420–450 s: 0.62–0.72) and C# major (390 s: 0.846, 480 s: 0.722), closing on C# minor (510–540 s: 0.69–0.71). Chroma 300–540 s: Ab 0.40–0.53, C# 0.38–0.51, E 0.34–0.36 — the C#/G# region. Two readings are possible and the data cannot decide between them: (a) genuine i–v motion in C# minor with relative-major lifts, or (b) a third-toggle vamp on C# (C# min ↔ C# maj) of the ARTIFICIAL INSTRUMENTS type, with the G# minor reads as the dominant side of the same ambiguity. Either way, the back half never returns to Eb — the opening key is gone for good.
- Negatives: no leading-tone or dominant-function evidence in the key/chroma data; no return to the opening key; the track ends on C# minor, a whole step below where it started.

## Timbre: the brightest track so far, ending low and loud

- Mean centroid 2433 Hz — brighter than DIAGNOSTIC OVERLOAD (1937 Hz) and sustained: the main body (1:35–4:01) lives at centroid 2400–3200 Hz with rolloff 4800–6600 Hz and ZCR 0.09–0.17. Brightest windows: 3578 Hz at 7:00, 3509 Hz at 6:15, 3433 Hz at 5:50. ZCR peaks at 0.1776 at 7:15, rolloff peaks at 7234 Hz at 6:15.
- The fracture darkens before the collapse does: centroid falls to 1388–1815 Hz through 4:00–4:25 (bandwidth ~2000 Hz, ZCR 0.035–0.07), a full 1000 Hz below the main-body level. The ear hears the structure weakening before the level bottoms out.
- The collapse valley (4:44–5:16) is spectrally mixed — centroid 1100 Hz at 4:50, then 2273–2696 Hz at 4:55–5:00 — the voice's repeated "breaks" refrain sits in a brighter, thinner texture than the fracture that precedes it.
- The ending is the timbral signature: the last three windows collapse in centroid (2867 Hz at 9:00 → 618 Hz at 9:15 → 977 Hz at 9:20 → 839 Hz at 9:25) and rolloff (6237 Hz → 1162 Hz) *while the level peaks* (−8.7 dB RMS at 9:20). Loud and low at once — the track doesn't fade, it sinks. The final window's ZCR (0.0132) is the lowest in the track.
- MFCC means shift with the sections: MFCC2 runs 60–90 in the bright main body, 120+ in the fracture (240–260 s), and 140–160 in the low ending (550–560 s), consistent with a real palette change at each structural turn rather than a single static sound.

## Dynamics: a silent start, a stable arch, a collapse, and the loudest ending

40.4 dB of nominal dynamic range, but that number is a trap: it is set by the single near-silent opening window (−49.1 dB). Excluding that window, the working range is 15.8 dB (−24.5 to −8.7 dB RMS), overall RMS −14.5 dB:

- Intro (0:00–0:08): −49.1 dB RMS, peak −31.1 dB — the quietest opening on the album so far, 25 dB below the track's own floor anywhere else.
- Entry (0:08–1:35): mean −18.9 dB, climbing from −23.0 dB to the −16 dB range.
- Main body I (1:35–4:01): mean −14.2 dB, the stable arch; loudest early window −10.7 dB at 3:55, peak −1.8 dB at 3:55.
- Fracture (4:01–4:44): mean −14.9 dB with the first real hole — −22.0 dB at 4:10, a 10 dB dip inside an otherwise stable section.
- Collapse (4:44–5:16): mean −20.5 dB, floor −24.5 dB at 5:05 — the deepest sustained valley in the track, 31 seconds long.
- Rebuild (5:16–9:27): mean −14.5 dB and rising throughout; the final minute is the loudest in the track — RMS −9.4 dB at 9:05, −8.7 dB at 9:20, peak −1.4 dB at 9:00. The track's maximum RMS and maximum peak both land in the last 30 seconds.

## The ending (its own section, because the ending is the point)

No fade, no decay — a sink:

1. **9:00** — the track's loudest peak (−1.4 dB) lands with RMS at −9.4 dB.
2. **9:15–9:25** — the spectrum collapses into the low end: centroid 618 Hz, rolloff 1162 Hz, ZCR 0.0115–0.0182, while the level stays at its maximum (−8.7 dB RMS at 9:20). The last thing the track does is get low, not quiet.
3. **9:27.0** — hard stop at 567.0 s. Final RMS window −8.7 dB — the loudest final window on the album so far.

The house doesn't fall and go silent. It falls, gets rebuilt out of low end, and ends louder than it started. The ending is the thesis in miniature: the collapse was load-bearing.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild:

1. **Near-silence cold open.** Start from a single window at −49.1 dB — not a fade-in, a void — then let the first downbeat arrive late (11.19 s). The track earns its grid by withholding it.
2. **The warning hole before the collapse.** A −22.0 dB dip at 4:10 with a 1000 Hz centroid drop, a full minute before the real collapse. The fracture tells you the structure is failing before the level proves it.
3. **Collapse as key change.** Drop the whole track a step (Eb minor → C# minor) *inside* the quietest valley (−24.5 dB at 5:05), so the modulation and the dynamic floor coincide. The key falls with the level.
4. **The six-fold refrain in the wreckage.** Repeat one line ("I didn't get the breaks") six times across the 31-second collapse valley (5:01–5:18). Repetition ratio 0.887 — the voice stutters where the structure breaks.
5. **Rebuild louder than the original.** After the collapse, climb past the pre-collapse level and put the track maximum (RMS −8.7 dB, peak −1.4 dB) in the final 30 seconds. The crisis is at 55% of the runtime; the climax is the ending.
6. **Loud-and-low close.** In the final 15 seconds, collapse the spectrum into the low end (centroid 618 Hz, rolloff 1162 Hz) while holding maximum level. The track ends heavy, not bright — it sinks instead of fading.

## Honest limits

- **No stems.** Everything is inferred from the stereo mix. Drum pattern, backbeat placement, hat subdivision, and swing are not established by the features JSON — the 4-beat bar grid is, the contents of the bar are not.
- **Key estimates are correlation-based** (Krumhansl). The Eb-minor hold (0.75–0.82, seven windows) and the C# minor arrival (0.767, chroma C# 0.68–0.81) are solid, but the back-half oscillation between C# minor, G# minor, and C# major cannot be resolved into "modulation" vs. "third-toggle vamp on C#" from correlation data alone — both readings fit the chroma, and the report states both rather than choosing.
- **The 40.4 dB dynamic range is misleading.** It is set by one 5-s near-silent opening window (−49.1 dB). The musically meaningful range, excluding that window, is 15.8 dB. The 129.2 per-minute BPM readings are likewise treated as estimator wobble, not tempo changes: the downbeat grid supports 136.0 throughout.
- **Transcript timing is unreliable even though vocals are flagged reliable.** The JSON says `has_vocals: true, vocals_reliable: true`, but segment boundaries are implausible — a run of segments on an exact 2.0 s grid (43.3–71.3 s), one segment spanning 181.3–247.8 s (66.5 s for one line), and no_speech_prob values that swing from 0.09 to 0.61 across adjacent segments. Treat the *words* as provisional evidence (the refrains repeat, matching the 0.887 repetition ratio, and the six-fold "breaks" refrain sits exactly inside the collapse valley) and the *timestamps* as unusable. A VAD-gated re-transcription would be needed to quote timings confidently.
- **Intent is inferred, not known.** "Collapse," "warning," "rebuild" are readings of structure, not quotes from you. The structure supports them; your intent is yours to confirm or correct.
