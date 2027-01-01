# Measurements Explained — INTERNALISM and COSMONAUT Rerun

This document explains every quantity used in the INTERNALISM and COSMONAUT rerun reports. It states what each quantity is, how the utility computes it, how to read it, and where it lies. The same explanations govern the DESENSITIZE measurements, because the instruments are the same instruments. Quantities are tagged as measured, estimate, or derived, because those three kinds of number deserve three different levels of trust.

## Loudness and dynamics

Integrated loudness in LUFS is a measured quantity governed by ITU-R BS.1770 and EBU R128. It applies K-weighting, which models the ear's sensitivity across frequency, and then it gates out silence and near-silence before averaging. It is not raw energy, and a raw RMS value is not a LUFS value. The rerun measured it with the loudnorm filter in ffmpeg, which implements the standard.

True peak in dBTP is a measured quantity that estimates the highest point of the reconstructed waveform between samples, using oversampling. A sample peak of 0.0 dBFS can hide a true peak above full scale, and decoded lossy audio overshoots further. Every COSMONAUT part measured above 0 dBTP, and that means some playback chains will clip material that looks legal in a sample-peak meter. The common delivery norm is a ceiling of -1 dBTP, and these masters do not meet it. That is a fact about headroom, and it is not a judgment about whether the masters sound good.

Loudness range in LU is a measured quantity from EBU Tech 3342. It is the distance between the 10th and 95th percentiles of short-term loudness after gating. It describes how much the loudness travels inside a track, and it says nothing about whether that travel is musical.

RMS level in dBFS is a derived quantity with no governing standard for music. It depends on the window and on whether the signal is mono or stereo. Crest factor is the distance between peak and RMS, and it is derived from both. A low crest factor usually means heavy limiting, and a high crest factor usually means transient material survives. Neither reading is a quality score.

Segment dynamic range in this rerun is a derived quantity shaped like loudness range but computed without gating, as the distance between the 95th and 10th percentiles of three-second RMS values. Silence and near-silence inflate it. It is useful for comparing tracks measured the same way, and it must not be quoted as standardized dynamic range.

## Spectrum and timbre

Spectral centroid in hertz is a derived quantity that states the energy-weighted center of the spectrum. A higher centroid usually reads as brighter. It is window-dependent and mix-dependent, and a single whole-track centroid hides the movement that matters in long-form music. The earlier album syntheses measured centroid in windows, and those windowed readings remain more informative than the whole-track values in this rerun.

Spectral tilt in decibels per octave is a derived quantity fitted across 100 Hz to 8 kHz. A steeper negative tilt means energy falls faster toward the top. It is a summary of balance, and two very different mixes can share one tilt value.

Band shares are derived pie arithmetic. Each share states what fraction of total spectral power fell in one frequency band. The shares sum to one by construction. A band share does not identify a source, so the vocal-band share in these reports is labeled a proxy every time it appears, because it is not a vocal measurement.

## Harmony and rhythm

Key estimation here is an estimate produced by correlating whole-track chroma against Krumhansl–Schmuckler major and minor profiles. Published accuracy on expert-labeled catalogs runs near 70 to 76 percent exact, and the common errors are relative major against relative minor and fifth relations. Both error modes are expected on INTERNALISM and COSMONAUT, because the music toggles thirds and drifts tonics inside one pitch collection. The whole-track key label is the weakest number in the rerun, and the earlier windowed harmony readings stand above it.

Tempo estimation here is an estimate produced by autocorrelating onset flux. Octave ambiguity is structural, which means half-time and double-time readings are not mistakes in the arithmetic. They are the estimator reporting a related pulse. The rerun produced exact half-time readings against the earlier grid-verified tempos, and the earlier values are the ones to trust.

## Stereo and silence

Stereo correlation is a derived quantity between -1 and 1. Values near 1 mean the channels carry nearly the same signal. The rerun medians of 0.87 for INTERNALISM and 0.91 for COSMONAUT mean both albums are strongly centered, with width reserved for texture rather than for the main body of the mix. Side energy share states the same fact from the other direction.

Head and tail silence are derived quantities measured against a -50 dBFS threshold on ten-millisecond RMS frames. No standard governs that threshold, so the threshold partly defines the answer. A quiet intro above -50 dBFS reads as no silence, and a fade below it reads as silence. The values are comparable across tracks measured identically, and they are not absolute statements about where the music starts.

## Structure and collective mode

Self-similarity in this rerun compares thirty-second band-energy vectors and reports the 95th percentile of pairwise cosine similarity. A high value means some sections share a spectral balance. It cannot locate a repeated passage, and it cannot prove that audio was copied. It is a screening proxy in the family of Foote and Cooper self-similarity matrices, reduced to one number.

Collective PC1 share is a derived quantity that states how much of the variance across nine band envelopes is carried by one principal component. The shuffled null, computed by independently shuffling each band, sits near 0.12. Every track on both albums measured far above its null, so the collective mode is present in every file. The global form of this measurement dilutes local coupling across long sectional tracks, so for INTERNALISM and COSMONAUT it is a lower bound rather than a full account.

Envelope mutual information in bits is a derived quantity that states how much knowing one band envelope reduces uncertainty about another, averaged across band pairs. It is computed from discretized ranks with the same bin count for every track, so comparisons are fair and absolute values carry a known upward bias.

Envelope phase locking value is a derived quantity between 0 and 1 that states how consistently band envelopes keep a phase relationship. Phase-amplitude coupling, reported as a modulation index, states whether low-frequency phase organizes high-frequency amplitude. Both measured low on these albums and on DESENSITIZE, which means the coupling in this music is carried by shared envelope shape and shared attacks rather than by phase locking.

Flux coherence is a derived quantity that correlates the positive spectral change across bands. It states whether the bands attack together. It measured higher on INTERNALISM and COSMONAUT than on DESENSITIZE, even while global PC1 measured lower, and that combination is the signature of sectional long-form construction.

Modulation peak frequency states where the collective envelope oscillates most strongly. Coherence time states how long the collective mode remembers itself, measured as the lag where its autocorrelation falls to 1/e. Short coherence times on long-form tracks reflect section changes resetting the envelope, and they should not be read as the music failing to cohere.

## What was not measured

No stems were separated in this rerun, so no stem balance, stem density, or stem groove number exists for these albums yet. The DeFormer twelve-stem analysis layer remains pending for the same reason it is pending on DESENSITIZE, namely that the checkpoint is gated and no run has been authorized. No transcription was run, so no lyric claim appears in these reports. No listener was measured, so nothing here states what these albums do to a person over time. Those absences are stated plainly because an unstated absence reads like a negative result, and it is not one.
