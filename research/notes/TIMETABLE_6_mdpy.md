# TIMETABLE — Final Synthesis Report
YOLO SNIPES · analyzed 2026-11-06 · 8:14.8 (494.8 s)

## The thesis

**This track is a clock that only runs forward, and it narrows as it goes.** D minor is stated once and never left — no modulation in 8:15, the minor third settled, the harmony eventually collapsing to a single pitch class. The tempo steps *up* at 3:00 instead of building gradually, the second half is louder than the first, and the loudest single moment in the whole track lands at 7:20, inside the finale. Where ARTIFICIAL INSTRUMENTS deconstructs the drop, TIMETABLE does the opposite: it takes one key, one grid, one direction, and squeezes everything into them until there is nothing left but D, loud, in the dark.

## Overview (what it actually is)

- **Tempo:** 143.6 BPM global, but the first three minutes run slower — the per-minute estimator reads 136 BPM for 0:00–3:00, then 143.6 from 3:00 on. The downbeat spacing agrees: ~1.72 s between downbeats before 180 s (≈139 BPM implied), ~1.67 s after (≈143.7 BPM). A gear-change at ~3:00, not a gradual accelerando. (Correction to the preliminary data: the features JSON `beat_times_s` are downbeats, not beats — 289 of them, ×4 = 1156 ≈ the 1153 `n_beats` field. Any beat grid derived from them as beats is wrong.)
- **Harmony:** D natural minor (D E F G A Bb C), stable for the entire track — 16 of 17 key windows read D min (confidence 0.44–0.74), the single exception a low-confidence Bb major blip at 1:00–1:30 (0.534), which is the bVI chord being read as a tonic, not a modulation. The minor third is settled: F beats F# in 40 of 50 chroma windows. After 4:03 the harmony thins to a near-pure D pedal — chroma D hits 0.96 at 4:00, 0.95 at 5:50, and 1.00 at 7:20.
- **Vocals:** none. This is an instrumental. (The transcription pass produced fluent pseudo-lyrics, but the transcript itself flags them unreliable: repetition ratio 0.904, avg_logprob −0.43, mean no-speech probability 0.53, and whole 34–79 s "segments" carrying a single short phrase — e.g. one segment spanning 187.3–266.3 s. That is music hallucination, not singing. No transcript text is quoted anywhere in this report.)
- **Structure:** 5 suggested sections, with a real tempo boundary inside the second one splitting it in two — so 6 sections in practice. The shape is a staircase, not an arch: quiet intro → mid-level first half → a dark 28-second valley → a louder, longer second half → a finale that contains both the loudest window and the deepest late cut in the track.

## Form: a staircase that narrows

The 6 sections (5 from `segments_suggested`, plus the tempo step at 180 s):

| # | Time | What happens |
|---|---|---|
| 1 | 0:00–0:35 | Intro — quietest stretch in the track (mean −19.1 dB RMS, opens at −30.5 dB), D minor stated, layers in |
| 2 | 0:35–3:00 | Groove A — first long statement at ~136 BPM (mean −10.3 dB); waves in and out, dips to −18.9 dB at 1:05 and −18.5 dB at 1:40, loud entries at 1:10 (−5.8 dB) |
| 3 | 3:00–3:35 | Groove B — the gear-change: tempo steps to 143.6 BPM (mean −8.0 dB), the first half's loudest sustained stretch before the valley |
| 4 | 3:35–4:03 | Valley — 28 s dark interlude (mean −11.3 dB, dip to −20.4 dB at 3:45); centroid collapses to 726 Hz at 3:35, the darkest timbral moment in the track |
| 5 | 4:03–7:19 | Pedal grind — the long peak: 3+ minutes, mean −6.4 dB, loudest sustained stretch in the track (loudest 30 s window −4.6 dB at 7:00–7:30); harmony collapses to near-pure D |
| 6 | 7:19–8:15 | Finale — opens on the loudest single window in the track (−2.4 dB at 7:20), then a −21.9 dB cut at 7:35, then a final loud-dark close (−2.7 dB at 8:00, ending −7.1 dB with centroid 749 Hz, the lowest rolloff in the track at 990 Hz) |

The logic, stated plainly: **the track gets louder and harmonically narrower in the same motion.** First half mean −10.3 dB with a full D-minor pitch set (D 0.56–0.64 mean chroma, Bb and C both present); second half mean −6.4 dB with D at 0.74 mean chroma and everything else fading. The climax is not a moment — it is the entire second half, and the finale refuses to spend it down: the loudest 5 seconds of the track are at 7:20, 89% of the way through.

Also concrete: 17 five-second windows sit below −14 dB RMS, and they are scattered through every section, not just the valleys — dips are punctuation here, not just transitions.

## Rhythm: a regular grid with one gear-change

- The grid is regular throughout. Downbeat intervals run 1.57–1.81 s with no dropout: beats are tracked continuously from 6.22 s to 492.54 s, and there is no arrhythmic passage in the beat spacing — unlike ARTIFICIAL INSTRUMENTS, the pulse never dissolves.
- The rhythmic event of the track is the tempo step at ~3:00 (180 s): ~136 BPM → 143.6 BPM, confirmed two ways (per-minute estimator and downbeat spacing, 1.72 s → 1.67 s). It lands exactly at the end of Groove A and the start of Groove B, so the gear-change *is* a section boundary.
- The first downbeat is not detected until 6.22 s — the intro's opening seconds are too quiet/sparse for the tracker, which matches the −30.5 dB opening window.
- What the data does **not** establish: the drum pattern. There is no onset or beat-strength analysis in the features, so four-on-the-floor, backbeat, and hat patterns cannot be confirmed from this pass. The regularity of the grid is consistent with a four-floor, but that is an assumption, flagged as such in Honest Limits.

## Harmony: one key, narrowing to one pitch

- 0:00–4:03: D natural minor, i–VI–VII vocabulary (D–Bb–C). Bb (the bVI) averages 0.33–0.40 chroma in the first two minutes and C (the bVII) 0.33–0.46 — the full natural-minor set is in play, and the one key-detector dissent (Bb major, 1:00–1:30, confidence 0.534) is the bVI chord being read as its own tonic. Same bVI-tonicization move as ARTIFICIAL INSTRUMENTS, but here it is a 30-second low-confidence blip, not a structural drift.
- **No third-toggle vamp.** This is the direct contrast with ARTIFICIAL INSTRUMENTS: F (minor third) beats F# (major third) in 40 of 50 chroma windows, and the 10 F# wins are all small (≤0.07) and mostly in the sparse second half where both values are low (0.10–0.27). The minor mode is settled, not toggled. A naive reading might call the late F# presence ambiguity; the numbers say it is residue in a thinning texture.
- 4:03–8:15: the D pedal. Mean chroma D rises from 0.60 (first four minutes) to 0.74 (after 4:00), with individual windows at 0.96 (4:00), 0.92 (4:10), 0.94 (4:20), 0.95 (5:50), and 1.00 (7:20, every other pitch class ≤0.17). The harmony does not modulate — it *evaporates*, leaving the tonic standing alone.
- Negatives: no leading tone (C# averages 0.31–0.36 early and is not functioning as one), no V–i cadence anywhere, no secondary dominants. The track ends on D, in D minor — the one thing ARTIFICIAL INSTRUMENTS refused to do. Resolution is not refused here; it is redundant, because the tonic was never left.

## Timbre: bright surface, dark hinges

- The track is brighter than ARTIFICIAL INSTRUMENTS and far less noisy. Spectral centroid runs 726–3760 Hz, mostly 2000–3600 Hz in the groove sections (section means: intro 1971 Hz, Groove A/B 2607 Hz, valley 1685 Hz, pedal grind 2139 Hz, finale 1714 Hz). Brightest windows: 3760 Hz at 4:45, 3646 Hz at 1:05, 3531 Hz at 2:10.
- Zero-crossing rate tops out at 0.177 (at 2:10) — nowhere near ARTIFICIAL INSTRUMENTS' 0.505 noise-shrapnel. There are no near-white noise bursts here; the brightness is present midrange/percussion, not digital shrapnel.
- **Darkness marks the hinges.** The two lowest-centroid windows in the track sit exactly on structural turns: 726 Hz (rolloff 1201 Hz) at 3:35, the valley entry, and 749 Hz (rolloff 990 Hz, the lowest rolloff in the track) at 8:10, the final window. A third, 809 Hz at 3:40, sits inside the valley. When the structure turns, the spectrum closes down.
- The finale's last window (8:10–8:15) is the timbral endpoint: centroid 749 Hz, rolloff 990 Hz, bandwidth 1302 Hz — the narrowest, darkest spectrum in the track, and it arrives at −7.1 dB RMS with a peak of 0.0 dB. Dark, but not quiet.

## Dynamics: unrelieved pressure, arriving late

28.1 dB of dynamic range (overall RMS −6.9 dB) — wider than ARTIFICIAL INSTRUMENTS' 17.6 dB, and shaped as a staircase rather than arches:

- The quietest 30 s in the track is the opening (0:00–0:30, mean −19.0 dB); the loudest 30 s is 7:00–7:30 (mean −4.6 dB). The track's dynamic center of gravity is at the end, not the middle.
- The dips are the punctuation: 17 windows below −14 dB, 9 below −18 dB. The deepest: −30.5 dB at 0:00 (the opening), −21.9 dB at 7:35 (inside the finale), −20.4 dB at 0:10 and at 3:45 (inside the valley). The 7:35 cut is the important one — a 19.5 dB drop from the −2.4 dB window at 7:20, fifteen seconds earlier, *inside* the final section. The finale cuts itself open and then keeps going.
- The master lives at the ceiling: 50 of 98 windows peak at −0.1 dB or above, 22 at exactly 0.0 dB. Like ARTIFICIAL INSTRUMENTS, loudness is managed by the limiter, not crushed past it — but here the limiter is pinned for roughly half the track, including the final window (peak 0.0 dB at 8:10).

## The ending (its own section, because it breaks the pattern)

Three gestures in 56 seconds, and none of them is a fade:

1. **7:20** — the loudest single window in the track (−2.4 dB RMS, peak 0.0 dB) opens the finale. The track peaks *as* it ends, rather than before ending.
2. **7:35** — a −21.9 dB cut, the deepest dip after the opening. Fifteen seconds after the loudest moment, the floor drops out — then the track climbs straight back to −5.7 dB by 7:40 and −2.7 dB by 8:00.
3. **8:10** — the final window: −7.1 dB RMS, peak still 0.0 dB, centroid 749 Hz, rolloff 990 Hz. Dark, loud, and then it stops. No fade, no reverb tail, no resolution gesture — it ends in D minor, on D, at the ceiling.

The ending is not an execution like ARTIFICIAL INSTRUMENTS' three-stage lowpass shutdown. It is a stomp: loud, then a cut, then loud-and-dark, then gone.

## Signature devices (for the generator — and for you)

These are the reusable moves, stated precisely enough to rebuild:

1. **Harmonic narrowing to a pedal.** Start with a full natural-minor pitch set (D mean chroma ~0.56–0.64, Bb and C present), then strip everything but the tonic over the second half until chroma D reads 0.96–1.00. The progression is not a sequence of chords — it is a subtraction. End on the tonic, alone.
2. **Tempo gear-change as section boundary.** Step the tempo ~136 → 143.6 BPM at a structural turn (~3:00 here, 37% of runtime) instead of building gradually. The step *is* the transition; no riser or fill is needed to justify it.
3. **Dark hinges.** When the structure turns, collapse the spectrum: centroid to ~726–749 Hz, rolloff to ~990–1201 Hz. Use it at the valley entry and at the final window — the two places the listener needs to feel a turn.
4. **A cut inside the finale.** Place the deepest late dip (−21.9 dB at 7:35) *after* the loudest window (−2.4 dB at 7:20), inside the closing section, then climb back immediately. The finale interrupts itself instead of winding down.
5. **Settled minor third (device by absence).** Keep F clearly above F# (40/50 windows) so the minor mode is never in doubt — the opposite of the third-toggle vamp. The tension here comes from narrowing and loudness, not from harmonic ambiguity.
6. **Limiter as ceiling.** Hold the master at 0 dBFS for ~half the track (50/98 windows ≥ −0.1 dB peak) so the loud sections feel pressed against a hard limit rather than open-ended.

## Honest limits

- **No stems.** Everything is inferred from the stereo mix. Exact drum programming, bass voicing, and synth design are reconstructed from spectral behavior, not observed.
- **Drum pattern unconfirmed.** The features JSON has no onset or beat-strength analysis, so four-on-the-floor, backbeat, and hat patterns cannot be verified for this track. The regular 143.6 BPM grid is consistent with a four-floor but does not prove one — the generator hints assume it and should be treated as provisional.
- **Key estimates are correlation-based** (Krumhansl). The D-minor reading is strong (16/17 windows, confidence up to 0.743, and the chroma D-dominance corroborates it independently), but the single Bb-major window (confidence 0.534) and the low-confidence window at 2:00 (D min, 0.44) are where the detector is least sure. The i–VI–VII progression labels are inferred from chroma averages, not from observed chord voicings.
- **Section boundaries are candidate suggestions**, not ground truth. `segments_suggested` gives only 5 boundaries; the 180 s split is added from the tempo step, and the internal waves inside Groove A (dips at 1:05, 1:40) are read from the 5 s RMS windows, not from a dedicated structure pass.
- **Intent is inferred, not known.** "Narrowing," "staircase," "stomp" — these are readings of structure, not quotes from you. The structure supports them; your intent is yours to confirm or correct.
- **The transcript is hallucination, not lyrics.** Whisper (tiny model) produced fluent English with a 0.904 repetition ratio and identical avg_logprob values stamped across dozens of segments — the signature of a model inventing speech over music. Treat the track as instrumental; do not quote any transcript text as lyrics.

---

*Single-pass synthesis from the features and transcript JSONs (no re-analysis run). Raw feature data: `~/workspace/music-utility/analyses/12_TIMETABLE.features.json`, `~/workspace/music-utility/analyses/12_TIMETABLE.transcript.json`.*
