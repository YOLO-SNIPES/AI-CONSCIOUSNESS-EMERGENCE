# DECEPTIVE PERCEPTIONS — Final Synthesis Report
YOLO SNIPES · analyzed 2026-11-06 · 14:10.6 (850.6 s)

## The thesis

**Every signal in this track lies about itself.** The loudest moment in 14 minutes hides inside the quietest section. The key changes its mind every thirty seconds and the tempo sags ten BPM in the middle before recovering, so nothing you lean on stays put. The deepest valleys are scattered through the whole track instead of placed after the peaks, so the floor keeps disappearing without warning. And the lyrics — a coherent, on-theme chorus about frequency, static, and silence — may not exist at all: the transcript that reports them has the exact fingerprint of the hallucination that invented 101 fluent segments for the confirmed-instrumental ARTIFICIAL INSTRUMENTS. The title is not a mood, it's the method: perception deceives, and the track stages that deception structurally, at every level, including possibly in the machine listening to it.

## Overview (what it actually is)

- **Tempo:** 136.0 BPM global, but it is not stable the way ARTIFICIAL INSTRUMENTS was. Per-minute reads run 143.6 (0:00–2:00) → 136 (2:00–3:00) → 129.2 (3:00–5:00) → 136 (5:00–9:00) → 143.6 (9:00–14:10): a real tempo arch, sagging ~14 BPM in the middle and climbing back. The per-minute values are quantized estimates, so treat the shape as real and the exact numbers as approximate.
- **Harmony:** F minor home key for the first two minutes (confidence 0.55–0.73), then it will not sit still. F flips to F major at 2:00, the middle wanders through D major and a clean E minor ↔ G major oscillation (6:00–8:30, confidence up to 0.825 — the most confident reading in the track), F minor returns at 8:30–10:00, and the last four minutes are low-confidence wandering (0.27–0.64) that ends on F#. No cadential motion is visible in the 30 s key reads anywhere.
- **Vocals:** unconfirmed — probably hallucinated, do not treat as vocal. (Full reasoning in the vocals paragraph below and in Honest Limits. The short version: 206 segments covering 776.4 of 850.6 s — 91% of the track, with no gap larger than 2.3 s after the first 40 s — no vocalist sings 13 of 14 minutes continuously; the text degrades into incoherent word salad in the back half; and there was no VAD-filtered pass, which is exactly the missing check that let the ARTIFICIAL INSTRUMENTS hallucination through.)
- **Structure:** 9 sections from the suggested boundaries, the RMS trace, and the spectral trace. The shape is not two arches like ARTIFICIAL INSTRUMENTS — it's one long first arc (4:20), a 29-second abyss that contains the loudest hit on the record, a long wandering middle, two short dark interludes, and a final stretch that ends loud and dark with no fade.

## Form: one long arc, an abyss, and a loud dark ending

The 9 sections:

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:07 | Threshold — near-silence (−28.7 dB RMS in the opening window); the beat tracker finds no downbeat until 15.91 s |
| 2 | 0:07–4:20 | First arc — F minor, builds to −5.3 dB at 1:40, pullback with dips to −20.9 dB, rebuild to −4.9 dB at 3:25; key flips F min → F maj at 2:00 |
| 3 | 4:20–4:49 | Abyss + slam — plunges to −25.9 dB at 4:25, then the loudest window of the track (−3.8 dB at 4:40) as a near-pure sub-bass hit (centroid 444 Hz, rolloff 725 Hz, ZCR 0.007) |
| 4 | 4:49–8:26 | Middle — opens with a second dip cluster (−22.2 dB at 5:00), then the sustained E minor ↔ G major oscillation, 6:00–8:30 |
| 5 | 8:26–8:37 | Interlude — 10.6 s sub drop at 8:30 (−5.4 dB, centroid 594 Hz, rolloff 1107 Hz, ZCR 0.011) |
| 6 | 8:37–10:32 | Second stretch — brightest ZCR in the track (0.222 at 8:50), dips to −20.7 dB at 9:15, peaks −5.4 dB at 10:20–10:25 |
| 7 | 10:32–10:55 | Dark interlude — centroid 511–942 Hz, rolloff 832–1785 Hz, RMS falls to −18.9 dB |
| 8 | 10:55–14:03 | Final stretch — key wandering at low confidence (0.27–0.64), peak −5.2 dB at 13:35 |
| 9 | 14:03–14:10 | Ending — loud and dark: −6.7 dB RMS, centroid 485 Hz, rolloff 680 Hz, final chroma window F# at 1.0. Hard stop at 850.5 s, no fade |

The logic, stated plainly: **the loudest window (−3.8 dB at 4:40) is buried inside the quietest section, not placed at a climax.** There is no climax in the normal sense — no single apex the track builds toward and releases from. Instead the track keeps the level high and the floor unreliable: 14 windows sit at or below −20 dB, scattered from 0:00 to 11:15, so a drop-out can arrive anywhere. The ending inverts ARTIFICIAL INSTRUMENTS' dark quiet coda: this one ends loud (−6.7 dB) and dark (centroid 485 Hz) at the same time, and stops dead.

## Rhythm: a tempo arch over a steady grid

- Four-on-the-floor implied at 136 BPM global. The `beat_times_s` are **downbeats, not beats** — 475 bar starts from 15.91 s to 843.33 s, spacing ~1.64–1.77 s, and 475 × 4 = 1900 = `n_beats`. Any beat grid derived from them as beats is wrong by 4×. Mean spacing 1.746 s → ~137 BPM, consistent with the 136 global.
- **The tempo arch is the rhythmic story.** 143.6 for the first two minutes, sagging to 129.2 across 3:00–5:00, back to 136, then 143.6 from 9:00 to the end. The sag coincides with the pullback and the abyss section; the recovery coincides with the second stretch. Whether the slowdown is a performed ritardando or the estimator locking onto a different subdivision in sparser material cannot be settled from these numbers alone — but the arch shape (fast → slow → fast) is consistent across the per-minute reads, and the downbeat spacing agrees with it.
- No backbeat analysis is possible from these features, and no polyrhythm layer is visible in the data (unlike ARTIFICIAL INSTRUMENTS' 3:2 layer). Do not claim either.
- The beat tracker's silence in the first 16 s is itself information: whatever opens the track has no detectable pulse until ~0:16.

## Harmony: a home key that keeps changing its mind

- 0:00–2:00: F minor, confidence 0.55–0.73, the most stable stretch in the track. Chroma dominated by a C / C# / F cluster (C 0.77 at 0:10, F 0.68 at 1:30).
- 2:00: flips to F major (0.721) — a parallel-mode toggle on the same root, the same device family as ARTIFICIAL INSTRUMENTS' third-toggle, but here it reads as a single flip rather than a sustained vamp.
- 2:30–4:00: unstable — F# minor (0.359), B minor (0.537), D major (0.377). Low confidence throughout; the detector is guessing.
- 4:00–5:00: D major (0.66, 0.587). Chroma at 4:10 is D at 0.84, the single most dominant pitch class in the track — a pedal-like D.
- **5:00–8:30: the signature stretch.** G major / B minor / E minor reads alternate, and 6:00–8:30 is a clean alternation — E minor (0.825 at 6:00) → G major (0.709 at 6:30) → E minor (0.591 at 7:00) → G major (0.696 at 7:30) → E minor (0.744 at 8:00), one side per 30 s window. E minor and G major are relative major/minor (same key signature), so this is most plausibly a real two-chord vamp — i–III in E minor — that the Krumhansl read renders as mode-flipping, not detector noise. Highest-confidence harmonic passage in the track.
- 8:30–10:00: F minor returns (0.43–0.58), weaker than the opening.
- 10:00–14:00: low-confidence wandering (0.27–0.64) through A# minor, C# major, D minor, F# minor, C# minor, D major. Sparse windows sharpen into single pitch classes — F 0.86 at 10:30, C# 0.88 at 10:40 — pedal tones rather than chords.
- 14:00–14:10: F# minor (0.711), and the final chroma window (14:10) is F# at 1.0. The track ends on F#, a semitone above the F-minor home it started in — displaced, not resolved.

Negatives: no V–i cadence, no leading-tone motion, and no stable modulation is visible anywhere in the 30 s reads. What looks like modulation is mode-flipping on a static or relative root — the detector changing its mind, not the harmony changing key.

## Timbre: bright noise over a sub that keeps surfacing

- Overall spectral centroid mean 2692 Hz — brighter than ARTIFICIAL INSTRUMENTS' sub-dominated palette. Brightest windows hit 4168 Hz (3:00), 4067 Hz (2:05), 4060 Hz (1:00): the groove sections are genuinely bright, not just loud.
- **The sub keeps surfacing.** Four near-pure sub moments punctuate the track: 4:40 (centroid 444 Hz, rolloff 725 Hz, ZCR 0.007), 8:30 (594 Hz, 1107 Hz, 0.011), 10:35–10:40 (585/511 Hz, rolloff 890/832 Hz, ZCR 0.020/0.027), and the final window at 14:05 (485 Hz, rolloff 680 Hz, ZCR 0.025). In each case the centroid collapses below 600 Hz, the rolloff below ~1100 Hz, and the zero-crossing rate below 0.03 — the top end simply leaves. These are the track's punctuation marks, and they land at structural boundaries (the abyss, the interlude, the dark interlude, the ending).
- ZCR mean 0.099, max 0.23 — far below ARTIFICIAL INSTRUMENTS' noise-burst ceiling of 0.505. This track's brightness is tonal (hats, high synth content) rather than noise-shrapnel. The brightest ZCR window (0.222 at 8:50) sits in the second stretch, not in a breakdown.
- The master is limiter-pinned like its sibling: peak 0.0 dB in 24 of 170 windows (~14%), with peaks at −0.1 to −0.5 dB across most groove windows. Loudness is managed, not crushed — same ceiling discipline as ARTIFICIAL INSTRUMENTS, less of it.

## Dynamics: 24.9 dB of range, and the floor is everywhere

- Overall RMS −9.9 dB, dynamic range 24.9 dB (min −28.7 dB at 0:00, max −3.8 dB at 4:40) — wider than ARTIFICIAL INSTRUMENTS' 17.6 dB, and shaped differently.
- **The dips are scattered, not placed.** 14 windows sit at or below −20 dB: 0:00, 0:10, 0:20, 2:25, 2:45, 3:00, 3:15, 4:20, 4:25, 4:50, 4:55, 5:00, 9:15, 11:15. In ARTIFICIAL INSTRUMENTS the deepest silences followed the loudest sections like punishment; here the floor drops out in the intro, the pullback, the abyss, the middle, and the second stretch alike. There is no safe stretch of the track.
- The single most violent gesture is the abyss-to-slam inside section 3: −25.9 dB at 4:25 → −3.8 dB at 4:40, a 22.1 dB swing in fifteen seconds — and the slam is sub-bass, not a drop. It reads as the track lying about what a quiet section contains.
- Per-minute means tell the macro shape: −16.3 dB (0:00–1:00, quietest minute) rising to −10.9 dB by 3:00–4:00, the −13.0/−13.4 dB middle, then the loudest sustained stretch at the end — −8.8 dB (13:00–14:00) and −6.3 dB for the final 10 seconds. The track gets louder as it goes and ends at its loudest, which is the opposite of a fade-out arc.
- No smooth build exists anywhere: the per-minute means wobble (−12.5 → −14.7 → −10.9 → −13.0 → −13.4 → −11.2 → −11.6 → −9.1 → −10.7 → −10.1 → −11.4 → −10.1 → −8.8) instead of ramping. The track climbs in steps and keeps getting interrupted.

## The ending (its own section, because it's that deliberate)

Three facts, then a cut:

1. **The final stretch is the loudest sustained passage in the track** — per-minute mean −8.8 dB at 13:00–14:00, peak −5.2 dB at 13:35. The track does not wind down; it stays up.
2. **The last 10 seconds darken while staying loud.** Centroid collapses to 485 Hz and rolloff to 680 Hz at 14:05 while RMS holds at −6.7 dB. Loud and dark at once — the opposite of ARTIFICIAL INSTRUMENTS' quiet dark coda.
3. **14:10.5 — hard stop.** Final window −6.7 dB RMS, then nothing. No fade, no tail, no resolution — and the last pitch is F#, a semitone off the home key. The machine cuts out mid-sentence, on the wrong note.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild:

1. **Abyss-then-sub-slam.** Drop the floor out (−22 to −26 dB for ~10 s), then answer with the loudest hit in the track as near-pure sub-bass (centroid <600 Hz, rolloff <1100 Hz, ZCR <0.03) — not a drop, a detonation underneath the silence. Used at 4:20–4:49; the 22.1 dB swing in 15 s is the track's single most violent gesture.
2. **Relative major/minor oscillation.** Two-chord vamp between relative major and minor (here E minor ↔ G major), one side per ~30 s, sustained for 2.5 minutes (6:00–8:30). Tension from mode ambiguity over a shared key signature — the Krumhansl read flips because the vamp is genuinely ambiguous. Do not "fix" it into one key.
3. **Scattered floor drops.** 14 windows at or below −20 dB spread across the whole runtime, not placed after peaks. The rule here is the opposite of ARTIFICIAL INSTRUMENTS: the floor can disappear anywhere, so no section ever feels safe.
4. **Sub-surface punctuation.** At each structural boundary, the top end leaves entirely (centroid <600 Hz, rolloff <1100 Hz, ZCR <0.03) for one or two 5 s windows — 4:40, 8:30, 10:35–10:40, 14:05. The sub is the narrator: when it surfaces alone, the track is turning.
5. **Tempo arch.** 143.6 → 129.2 → 143.6 across the runtime, sagging in the middle third and recovering. The slowdown coincides with the pullback/abyss; the recovery coincides with the second stretch. Tempo as a structural signal, not a metronome setting.
6. **Loud dark ending.** Final 10 s hold −6.3 dB mean while the spectrum collapses below 700 Hz rolloff, then a hard stop on a pitch a semitone off home (F# vs F). End loud, end dark, end wrong — no fade, no resolution.

## Honest limits

- **Vocals are unconfirmed — treat this as instrumental until a VAD-gated re-transcription says otherwise.** The transcript claims 206 segments of fluent English across 776.4 of 850.6 s (91% coverage, no gap over 2.3 s after 0:40), with avg_logprob −0.508, repetition_ratio 0.947, language probability 0.915, and per-segment no_speech_prob ranging 0.039–0.666. Points for real vocals: the opening chorus is coherent, on-theme ("This is the frequency where all of my doubts get transmitted"), and repeats verbatim. Points against: 91% continuous coverage is implausible for any vocal performance; the text degrades into incoherent word salad in the back half ("A national stand / Mathematically strict / The suggestion box opened / The public hospital… Dicks are already my own"); repetition_ratio 0.947 is itself a classic hallucination marker; the model is Whisper tiny, the weakest; and there was no VAD-filtered pass — the exact missing check that let a 101-segment hallucination through on ARTIFICIAL INSTRUMENTS, a confirmed instrumental. The guard's `vocals_reliable: true` is not evidence; it is the flag that failed last time. Do not quote these "lyrics" as the track's words.
- **No stems.** Everything is inferred from the stereo mix. Drum programming, exact voicings, and whether any vocal exists are reconstructed from spectral and statistical behavior, not observed.
- **Key estimates are correlation-based** (Krumhansl) — solid on the stable F-minor opening and the high-confidence E minor/G major oscillation, unreliable exactly where the harmony is most interesting (the low-confidence wandering of the last four minutes, 0.27–0.64). The relative-major/minor oscillation reading is high-confidence because it explains the detector's clean 30 s alternation; treat the 2:30–4:00 and 10:00–14:00 key labels as guesses.
- **Tempo values are quantized estimates.** The per-minute BPMs step in discrete values (143.6 / 136.0 / 129.2); the arch shape is trustworthy, the exact BPM at any minute is approximate.
- **Intent is inferred, not known.** "Deception," "lying," "punishment" — these are readings of structure, not quotes from you. The structure supports them; your intent is yours to confirm or correct.

---

*Single-pass synthesis from the features and transcript JSONs (no audio was heard). Raw feature data: `~/workspace/music-utility/analyses/08_DECEPTIVE_PERCEPTIONS.features.json`, transcript: `~/workspace/music-utility/analyses/08_DECEPTIVE_PERCEPTIONS.transcript.json`.*
