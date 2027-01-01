# Measurements Research — what the utility's numbers mean

Scope: the measurement methods and quantities themselves, as used in
`PROXY-AND-ANGLES.md` and the Music Utility Dashboard. Not a comparison of
Jacob's music to anyone else's, not genre norms, not enforcement context.
For each quantity: what it is, how it is computed, the governing standard if
one exists, and known limits/error. Utility definitions are quoted from the
proxy document header: silence = head/tail below −50 dBFS; stereo corr
1 = mono-identical; segment DR = p95−p10 of 1 s RMS; sub share = 20–60 Hz
energy share; vocal-band share = 300–3400 Hz share (proxy, not vocals);
self-sim = p95 correlation of 5 s band-vectors >30 s apart; peak overshoot
>0 dB is decoded AAC float overshoot.

---

## 1. LUFS / LKFS integrated loudness

**What it is.** A perceptual loudness level for a whole programme/track,
in Loudness Units relative to Full Scale. LUFS (EBU naming) and LKFS (ITU
naming) are the same quantity; 1 LU = 1 dB of level change.

**Standard.** ITU-R BS.1770 (current −5, 2023), *Algorithms to measure
audio programme loudness and true-peak audio level*; EBU R 128 builds
delivery targets on it (−23 LUFS broadcast), EBU Tech 3341 defines the
meter (momentary 400 ms, short-term 3 s, integrated gated).

**How computed.** Four stages: (1) K-weighting — a high shelf (~+4 dB above
~1.5–3 kHz, modelling the head) plus a high-pass (RLB, ~38 Hz, about
−5.5 dB at 40 Hz, −13 dB at 20 Hz); (2) mean square per channel;
(3) channel-weighted sum (L/R/C weight 1.0, surrounds 1.41, LFE excluded);
(4) gating over 400 ms blocks overlapping 75%: discard blocks below
−70 LUFS (absolute gate), then discard blocks more than 10 LU below the
surviving average (relative gate). Loudness = −0.691 + 10·log₁₀(weighted
sum), the offset cancelling K-filter gain at 1 kHz.

**Limits.**
- K-weighting deliberately under-weights deep bass, so sub-heavy material
  reads quieter in LUFS than its raw energy suggests. LUFS is not energy.
- Gating means silence and quiet passages are excluded by design; a long
  silent tail does not drag integrated loudness down. This is correct for
  loudness, wrong if you want total energy.
- BS.1770 itself warns it is "not, in general, suitable" for pure tones; it
  was validated on programme material in listening tests.
- Implementation detail matters at non-48 kHz rates: the standard prints
  filters for 48 kHz and asks for the same response elsewhere, so meters
  differ slightly in resampling/filter design (fractions of a dB).
- ffmpeg `mean_volume` (used for loudness deltas in the proxy doc) is
  **not** LUFS: it is an ungated, unweighted mean level. It ranks tracks
  roughly but is not comparable to a BS.1770 number.

## 2. RMS level

**What it is.** Root mean square: sqrt(mean(x²)) over a window or whole
file, expressed in dBFS as 20·log₁₀(RMS). It is the energy-average level —
the DC level that would deliver the same power.

**How computed.** Square every sample, average, square-root. Window choice
is part of the definition: whole-file RMS, 1 s segment RMS, and 20 ms
window RMS are different quantities with the same name.

**Limits.**
- No frequency weighting: 40 Hz and 3 kHz count equally, unlike hearing.
- Whole-file RMS is dragged down by silence (unlike gated LUFS) and says
  nothing about distribution over time.
- Convention trap: some meters follow AES17 and add 3 dB so a full-scale
  sine reads 0 dBFS RMS instead of −3.01 dBFS. Two "RMS" numbers can
  differ by exactly 3 dB from convention alone.
- Mono downmix vs per-channel vs power-sum across channels changes the
  value; the method must be stated.

## 3. Crest factor

**What it is.** Peak level minus RMS level, in dB:
crest = 20·log₁₀(peak/RMS). Reference points fixed by waveform shape:
sine 3.01 dB, triangle/sawtooth ~4.8 dB, square 0 dB.

**How computed.** One peak (sample peak unless stated) and one RMS over the
same span. Gain-invariant: turning a file up/down moves both terms equally.

**Limits.**
- A single transient sample sets the peak, so one click or one overshoot
  sample inflates crest for the whole file.
- Whole-file crest mixes micro-dynamics (transients) with macro-dynamics
  (quiet intro vs loud chorus); it cannot separate them.
- Depends on the RMS window/convention (see §2) and on whether peak is
  sample peak or true peak (§7) — typically a few tenths of a dB apart,
  more after lossy coding.
- Crest is a shape measure, not loudness and not quality: loud and quiet
  masters can share a crest factor.

## 4. Dynamic range — and the utility's "segment DR"

**What it is.** "Dynamic range" has at least three incompatible meanings:
(a) peak-to-noise-floor of a system/format (~6.02 dB per bit);
(b) peak-to-quietest-signal in a recording; (c) percentile spread of
short-term levels over time. The utility uses (c): **segment DR =
p95 − p10 of 1 s RMS values**, in dB.

**Nearest standard.** EBU Tech 3342 Loudness Range (LRA): p95 − p10 of
3 s short-term **K-weighted gated loudness** (absolute gate −70 LUFS,
relative gate −20 LU), in LU. Tech 3342 explicitly says LRA should not be
confused with dynamic range or crest factor. The utility's segment DR is
LRA-shaped but differs in three ways: 1 s instead of 3 s windows, raw RMS
instead of K-weighted loudness, and **no gating**.

**Limits (consequences of no gating).**
- Silence counts. A long quiet/silent tail occupies the bottom percentiles
  and inflates segment DR — exactly the MIND MY MIND case (23.6 s tail →
  38.8 dB, album max). That number measures tail length as much as
  musical dynamics. LRA's −20 LU relative gate exists to prevent this.
- Percentiles are robust to single events (one gunshot, one fade) by
  design; they also hide how long extremes last beyond the percentile cut.
- 1 s windows blend transients into section level; segment DR is a
  macro-dynamics measure and cannot see compression of individual hits.
- Values are only comparable under identical window/percentile/gating
  choices. Segment DR ≠ LRA ≠ DR-meter (e.g. TT DR) numbers.

## 5. Stereo correlation

**What it is.** Normalized cross-correlation of L and R over a window:
r = Σ(L·R) / sqrt(ΣL² · ΣR²), bounded −1 to +1. +1 identical (mono),
0 uncorrelated, −1 polarity-inverted (cancels in mono). For equal-power
channels, side/mid power = (1−r)/(1+r) and mono-sum drop =
10·log₁₀((1+r)/2) dB, where M=(L+R)/2, S=(L−R)/2.

**How computed.** Whole-file in the utility; 100–300 ms windows in
real-time meters. Window length is part of the definition.

**Limits.**
- One number for all frequencies: bass can be mono while highs are wide
  and the average hides both. Multiband correlation exists for this reason.
- Whole-file r is energy-weighted: loud sections dominate; a wide quiet
  intro barely moves it.
- r measures similarity, not width directly, and not balance: identical
  channels at different levels still read +1.
- Correlation is not a phase angle for complex music (r = cos φ holds only
  for a single-frequency pair); do not convert r to degrees.
- Silence handling and DC offset affect the sum; meters differ.

## 6. Spectral centroid and spectral tilt/slope

**Centroid.** Magnitude- (or power-) weighted mean frequency of a frame's
spectrum: μ₁ = Σ fₖ·sₖ / Σ sₖ. Tracks perceived brightness. Whole-file
centroid averages frames (energy weighting varies by implementation).

**Tilt/slope.** Least-squares regression of log-power vs log-frequency,
in dB/octave. Near 0 = flat spectrum; steep negative = low-frequency
dominated. (In phonetics "spectral tilt" sometimes means skewness, the
third spectral moment — a different quantity with the same name.)

**Limits.**
- Centroid is dominated by wherever energy mass sits; with most energy in
  sub/bass, centroid lands in the hundreds of Hz even for bright-sounding
  tracks. It is a balance point, not "where the highs are."
- Magnitude-weighted (w=1) vs power-weighted (w=2) centroids differ
  systematically; FFT size, window, frequency range, and frame averaging
  all move the number. Cross-tool comparisons need identical settings.
- Tilt depends on the fitted frequency range; fitting 20 Hz–20 kHz vs
  100 Hz–10 kHz gives different slopes on the same file, and a spectrum
  with a shelf/notch is poorly described by one straight line.
- Both are level-invariant shape measures; neither says how loud anything
  is, and lossy coding (lowpass, bit allocation) shifts both.

## 7. Sample peak, true peak, and codec overshoot

**Sample peak.** Largest absolute stored sample, dBFS. Exact, trivial.
**True peak.** Highest point of the reconstructed continuous waveform,
dBTP, estimated by oversampling (BS.1770 Annex 2: minimum 4× at 48 kHz)
and reading the peak of the interpolated signal. True peak ≥ sample peak
always; the gap is the inter-sample peak.

**Standards.** BS.1770 Annex 2 (method); EBU R 128 max −1 dBTP in
production; AES TD1008 recommends ≤ −1 dBTP at lossy codec input.

**Limits/error.**
- 4× oversampling is a conformance floor, not exact: worst-case under-read
  ~0.55 dB for content up to 0.45·fs, ~0.69 dB at Nyquist; 8× cuts this
  to ~0.14–0.17 dB. EBU Tech 3341 accepts true-peak readings −0.4/+0.2 dB
  on test signals.
- A sample-peak meter (most DAW meters, ffmpeg `max_volume`) cannot see
  inter-sample peaks at all. "Every file peaks at 0.0" in the proxy doc is
  a sample-peak statement; true peaks are at or above it.
- Lossy decode overshoot: AAC/MP3 decoding routinely produces float
  samples above the encoder's input peak, so decoded peaks >0 dBFS are
  expected arithmetic, not necessarily clipping in the original master —
  but they will clip any fixed-point stage downstream without headroom.

## 8. Band-energy share (sub % and vocal-band %)

**What it is.** Energy inside a frequency band divided by total energy,
as a percentage. Utility: sub = 20–60 Hz share; vocal-band = 300–3400 Hz
share, explicitly a proxy, not a vocal measurement.

**How computed.** FFT/STFT power summed over bins in band vs all bins,
averaged over the file. Band edges, FFT size (low-frequency resolution),
and windowing are part of the definition.

**Limits.**
- Pie-chart arithmetic: shares sum to 100%, so one band growing shrinks
  every other share even if their absolute energy is unchanged. A share
  drop is not evidence a band got quieter.
- Raw energy share is dominated by low frequencies (kick/sub carry far
  more energy than hats at equal perceived loudness; hearing sensitivity
  varies with frequency, ISO 226). Small mid/high percentages are normal
  arithmetic, not absence.
- Band share cannot attribute energy to sources: 300–3400 Hz contains
  vocals, snare body, synth harmonics, guitar, and more. "Vocal-band %"
  must never be read as vocal level or presence.
- Per-octave normalization (dividing by band width in octaves) gives a
  different, flatter picture; share-% and per-octave-dB numbers are not
  interchangeable.
- Low bands need long FFT windows for resolution; short windows smear
  sub energy across bins and bias the share.

## 9. Head/tail silence detection

**What it is.** Span from file start (or to file end) during which level
stays below a threshold. Utility threshold: −50 dBFS.

**How computed.** Windowed level (RMS or peak per short window, commonly
20 ms) compared against threshold; first/last window above threshold
marks the boundary. Threshold, window, and level type define the result.

**Limits.**
- There is no standard threshold. Common choices range −35 to −60 dBFS
  (ffmpeg silencedetect default −60 dB / 2 s). The same file yields
  different "silence" lengths at different thresholds; −50 dBFS is a
  stated convention, not a fact about the file.
- Level-based detection cannot distinguish quiet signal (reverb tail,
  fade, room tone, dither) from silence, nor loud noise from content.
  Voice-activity detection (learned classifier) is the alternative for
  speech; it does not apply to music tails.
- A fade-out crosses any threshold at some point, so tail-silence length
  partly measures fade shape and threshold choice, not just dead air.
- Lossy coding adds encoder delay/padding samples and can raise the noise
  floor, shifting boundaries by milliseconds to tens of milliseconds.
- Consequence in the utility: tail silence feeds segment DR (§4) and
  whole-file RMS (§2); both inherit threshold sensitivity.

## 10. Self-similarity (repeated-section proxy)

**What it is.** Pairwise similarity between feature vectors at different
times, assembled into a self-similarity matrix (SSM). Utility reduction:
p95 correlation of 5 s band-vectors separated by >30 s — a single-number
proxy for "how strongly does some later part resemble an earlier part."

**Method lineage.** Foote (2000) novelty segmentation: checkerboard kernel
correlated along the SSM diagonal finds section boundaries; Cooper &
Foote (2003) structural similarity for summarization. Standard features
are chroma (12 pitch classes) or MFCC/band spectra; cosine similarity is
the usual metric. Repeated sections appear as off-diagonal blocks/stripes.

**Limits.**
- The p95 reduction discards the matrix structure: it cannot say where
  repeats occur, how many, or whether the match is chorus-to-chorus vs
  two similar drops. It is a screening statistic, not structure analysis.
- Feature choice decides what "similar" means: band-energy vectors match
  on timbre/level shape, chroma on harmony. Same track, different feature,
  different score.
- Cosine similarity is level-invariant, so a quiet repeat and loud
  original match; that is a feature for structure, a bug for dynamics.
- The >30 s separation excludes local repetition (loops, bars) by design;
  scores depend on that cutoff and on the 5 s vector length.
- High self-similarity is expected in loop-based music and is not, by
  itself, evidence of copied audio; it measures resemblance, not identity
  (hash comparison measures identity).

## 11. Key estimation

**What it is.** A label (root + major/minor) inferred from pitch-class
content. Classic method: chromagram (energy folded into 12 pitch classes,
e.g. constant-Q chroma or HPCP), averaged over the track, correlated
against 24 rotated major/minor templates (Krumhansl–Schmuckler profiles
or variants); best correlation wins. Neural models learn the mapping.

**Error structure (measured, external benchmarks).**
- Dominant errors are systematic, not random: relative major/minor
  (C major vs A minor, same pitch-class set), perfect-fifth neighbours,
  parallel major/minor. MIREX/mir_eval scoring encodes this: 1.0 exact,
  0.5 fifth, 0.3 relative, 0.2 parallel.
- Exact-key accuracy on real catalogs (GiantSteps, expert labels) is
  roughly 70–76% for current detectors (Essentia ~69.5%, CNN ~75.7% in
  one published benchmark); top-3 recall is far higher (~98% in a
  synthetic-profile study), meaning the true key is usually near the top
  even when top-1 is wrong.
- Detuning from A440, modulation/key change mid-track, modal writing,
  heavy distortion/sub content, and sparse tonal content all degrade it.
- A single whole-track label cannot represent tracks that change key;
  the label is a dominant-key summary.

**Implication for utility numbers.** API-provided key (Audius) is an
estimate from an undisclosed estimator; treat root as ±fifth/relative
uncertain and mode as the least reliable part. Key-distance calculations
(circle-of-fifths steps) inherit that uncertainty.

## 12. Tempo (BPM) estimation

**What it is.** Dominant pulse period inferred from onset patterns.
Classic method: onset envelope (spectral flux) → autocorrelation or
tempogram → peak period, converted BPM = 60/period, often with a prior
favouring a plausible BPM range. Neural tempo models (e.g. TempoCNN)
learn from labelled data.

**Error structure (measured, external benchmarks).**
- Octave/metrical errors dominate: half-time/double-time (70 vs 140),
  also 1.5×/⅔× levels. Autocorrelation inherently aligns at period
  multiples, so the estimator must choose a metrical level — a musical
  judgement, not a measurement.
- MIREX scoring reflects this: Accuracy 1 = within tolerance (4–8%
  depending on implementation) of reference; Accuracy 2 also accepts
  octave-related values. Published GiantSteps results: DSP detectors
  ~42–81% Acc1 depending on method/voting, pretrained CNN ~85–89% Acc1,
  ~98% Acc2.
- Ground truth itself is unsettled: two GiantSteps annotation rounds
  agree within 1 BPM on only ~68% of tracks, differing by octave on ~9%.
- Swing, rubato, tempo drift, sparse onsets, and half-time feels all
  increase error; a single BPM cannot represent a track that changes tempo.

**Implication for utility numbers.** API BPM is an estimate with
octave-level ambiguity, especially around 80 vs 160 and 70 vs 140.
Consecutive-track BPM deltas (transition table) are only as meaningful
as the metrical-level choices behind each value; a 68 BPM "jump" can be
one octave decision, not a tempo change.

## 13. DeFormer stem metrics (pending layer)

**What would be measured.** Per-stem derived quantities (energy share,
activity windows, balance) computed from model-estimated stems, without
keeping stem audio. These inherit separation error.

**Separation quality metric.** SDR (source-to-distortion ratio):
10·log₁₀(||target||² / ||error||²) in dB; 0 dB means error energy equals
target energy (silence scores 0 dB against any stem). cSDR is the
chunk-level version: SDR per 1 s window, median over windows (museval).
SI-SDR removes sensitivity to overall gain scaling. DeFormer authors
report 6.59 dB mean cSDR over 12 stems on an internal held-out set
(error ≈ 22% of stem energy), with pitched percussion and sfx near 0 dB
and drums/bass/vocals strongest; no independent replication at release.

**Limits.**
- Stem energy share is an estimate of an estimate: bleed between
  timbrally similar stems (piano/pitched-perc entanglement) moves energy
  between slots, so small shares and near-zero-cSDR slots (sfx,
  pitched_perc) should be read as "unresolved," not as measured absence.
- cSDR medians hide worst windows; a stem can score acceptably overall
  and fail in a specific section.
- Taxonomy is the model's: 12 instrument-family slots. Sounds outside the
  taxonomy are forced into the nearest slot; slot labels are not ground
  truth about instrumentation.
- Any per-stem measurement (centroid, correlation, crest) compounds the
  limits in §3–§8 with separation error; differences smaller than the
  separation error floor are not findings.

---

## Summary table

| Quantity | Standard? | Main limit |
|---|---|---|
| LUFS integrated | ITU BS.1770 / EBU R128 | K-weighting + gating by design; not energy |
| RMS | definition only (AES17 variant +3 dB) | window/convention dependent, unweighted |
| Crest factor | definition only | single-sample peak; mixes micro/macro |
| Segment DR (utility) | none; LRA (EBU 3342) is nearest | ungated: silence inflates it |
| Stereo correlation | definition only | broadband average hides per-band width |
| Centroid / tilt | definition only | settings-dependent; balance point, not brightness proof |
| Sample vs true peak | BS.1770 Annex 2; EBU/AES ceilings | 4× meter under-reads up to ~0.55 dB |
| Band share % | none | pie-chart arithmetic; no source attribution |
| Head/tail silence | none (threshold convention) | threshold choice defines the answer |
| Self-similarity p95 | Foote/Cooper method lineage | reduction loses where/how many repeats |
| Key | MIREX scoring convention | ~70–76% exact; relative/fifth errors |
| BPM | MIREX Acc1/Acc2 convention | octave ambiguity is structural |
| Stem metrics / cSDR | museval convention | separation error floor; taxonomy-forced |

## Sources

- ITU-R BS.1770 / EBU R128 / Tech 3341 overview: https://www.dvbcontrol.com/guides/loudness-measurement/ ; https://aisixteen.com/overtone-lab/blog/lufs-true-peak-ebu-r128/ ; https://unveilmusic.app/academy/m5-l2-lufs-explained
- EBU Tech 3342 Loudness Range: https://tech.ebu.ch/docs/tech/tech3342.pdf
- True peak vs sample peak, oversampling error: https://vitricaudio.com/guides/true-peak-vs-sample-peak ; https://hypnoviz.com/audio-analyzer/true-peak ; https://mazufa.com/blog/your-meter-is-lying-about-your-peaks/
- Crest factor / RMS: https://soundslikeyoumusic.com/learn/dynamic-range-crest-factor ; https://catto.ar/en/publicaciones/mapa-electronica/temas/senales-acusticas
- Spectral descriptors: https://in.mathworks.com/help/audio/ug/spectral-descriptors.html ; https://cymbalforensics.uk/analysis
- Stereo correlation: https://hypnoviz.com/audio-analyzer/stereo ; https://armonai.app/en/mixing/phase-correlation
- Band-energy share: https://morotune.com/notes/frequency-balance ; https://sunomaster.com/blog/spectral-balance-explained
- Silence detection thresholds: https://valmera.io/glossary/silence-detection ; https://kittokit.com/en/audio-silence-remover
- Self-similarity / Foote novelty: https://www.audiolabs-erlangen.de/resources/MIR/FMP/C4/C4S4_NoveltySegmentation.html ; https://developers.brizm.dev/technology/song-structure/
- Key/tempo estimation and error rates: https://www.soundverse.ai/blog/article/how-ai-identifies-key-and-tempo-of-audio ; https://cratefox.app/accuracy ; https://dev.to/dipak8080/bpm-detection-from-42-to-85-accuracy-with-a-pretrained-model-20al ; https://songkeyfinder.org/accuracy-benchmark
- Separation metrics / DeFormer: https://source-separation.github.io/tutorial/basics/evaluation.html ; https://www.alphaxiv.org/abs/2612.27220 ; https://www.engineermaxxing.com/veanors/papers/deformer.html
