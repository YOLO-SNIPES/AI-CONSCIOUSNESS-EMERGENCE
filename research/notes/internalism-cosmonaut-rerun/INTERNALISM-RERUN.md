# INTERNALISM — Rerun Through the New Capabilities

Jacob asked on 2026-12-25 to re-run INTERNALISM and COSMONAUT through the new capabilities, the same treatment DESENSITIZE received. This report is that rerun for INTERNALISM. Every number in the tables was measured from the audio file named in the data file on 2026-12-25. Readings that go beyond the numbers are labeled inference or speculation in complete sentences. Nothing in this report is a lyric transcription, and no lyric is quoted as authoritative here.

All fourteen INTERNALISM tracks were re-measured. Track 11, GEOMETRY OF BELIEF, was measured from the canonical M4A copy held outside the library folder, and its duplicate WAV copy was not used. Track 14, ARTIFICIAL INSTRUMENTS, is not absent. Jacob corrected the earlier absence claim on 2026-12-25, identical copies were found in recoverable trash, and one canonical copy was restored to the library and re-run through the same capabilities as every other track. Its decoded duration is 861.87 seconds, which agrees with the earlier feature record of 861.89 seconds, and the duplicate trash copies were not analyzed, so no duplicate audio was measured twice.

The measured set runs 145.3 minutes across 14 files. The median integrated loudness is -11.48 LUFS. The median true peak is 0.51 dBTP. The median stereo correlation is 0.87, which means the mixes are strongly centered. The median collective-mode PC1 share is 0.470 against a shuffled null near 0.11, so the collective mode is real in every file and it is not an artifact of the instrument.

## Per-file measurements

Loudness, true peak, and loudness range come from the BS.1770 measurement in ffmpeg loudnorm. Key is a whole-track Krumhansl–Schmuckler chroma estimate, and it is the weakest number in the table because relative major and minor share a pitch collection and because these tracks move their tonic inside one collection. Tempo is an onset-flux autocorrelation estimate, and half-time and double-time readings are structural ambiguity rather than error. The earlier album synthesis, which measured tempo and key in windows, remains the better source for those two quantities, and where this rerun disagrees with it the disagreement itself is reported below.

| track | length | LUFS-I | true peak dBTP | LRA | RMS dBFS | crest dB | stereo corr | segment DR dB | centroid Hz | key estimate | tempo estimate BPM | head silence s | tail silence s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 01 DIAGNOSTIC OVERLOAD | 12:03 | -12.43 | 1.37 | 8.0 | -13.83 | 15.32 | 0.718 | 9.05 | 2543 | A minor | 64.6 | 0.00 | 2.05 |
| 02 DIGITAL HOUSE OF CARDS | 9:27 | -12.69 | -0.12 | 8.2 | -14.46 | 13.94 | 0.853 | 9.09 | 2826 | A# minor | 68.0 | 2.89 | 0.00 |
| 03 HOW TO LOVE | 9:44 | -11.36 | 0.52 | 5.6 | -13.55 | 13.45 | 0.798 | 7.59 | 3008 | A minor | 143.6 | 0.00 | 0.14 |
| 04 MONASTERY | 10:20 | -11.32 | 0.58 | 3.0 | -12.88 | 12.18 | 0.912 | 7.40 | 3526 | A major | 143.6 | 0.00 | 0.65 |
| 05 OFFLINE | 5:34 | -12.23 | 0.00 | 4.0 | -13.76 | 13.73 | 0.895 | 6.86 | 3088 | F major | 68.0 | 1.58 | 0.01 |
| 06 LYRICAL DOOM | 11:12 | -8.38 | 2.06 | 6.1 | -9.96 | 11.68 | 0.874 | 8.29 | 2926 | F major | 68.0 | 1.18 | 0.01 |
| 07 USER & MACHINE | 7:32 | -19.84 | -4.99 | 5.5 | -21.56 | 15.58 | 0.828 | 9.11 | 3352 | D minor | 143.6 | 0.00 | 0.01 |
| 08 DECEPTIVE PERCEPTIONS | 14:11 | -11.59 | 0.55 | 8.1 | -9.87 | 10.36 | 0.956 | 14.14 | 3103 | A minor | 143.6 | 0.00 | 0.13 |
| 09 GHOST RIOTS | 8:46 | -13.65 | -0.05 | 6.5 | -15.70 | 15.50 | 0.817 | 8.59 | 2849 | A major | 184.6 | 0.00 | 0.64 |
| 10 ANGER MANAGEMENT | 10:16 | -8.59 | 1.37 | 4.2 | -10.37 | 11.64 | 0.836 | 7.65 | 3192 | D# major | 143.6 | 0.00 | 0.01 |
| 11 GEOMETRY OF BELIEF | 12:23 | -11.31 | 0.42 | 4.3 | -12.93 | 13.13 | 0.891 | 7.23 | 3420 | A minor | 107.7 | 0.00 | 0.01 |
| 12 TIMETABLE | 8:15 | -9.18 | 0.49 | 10.5 | -6.95 | 7.28 | 0.973 | 16.49 | 2613 | A# major | 71.8 | 1.35 | 0.13 |
| 13 ZERO DAY | 11:14 | -13.83 | 0.17 | 6.2 | -15.31 | 15.21 | 0.863 | 9.05 | 3068 | A minor | 68.0 | 0.00 | 0.01 |
| 14 ARTIFICIAL INSTRUMENTS | 14:22 | -11.08 | 0.57 | 6.7 | -9.73 | 10.30 | 0.940 | 12.82 | 3004 | A minor | 143.6 | 0.41 | 0.13 |

## Collective mode and second-sound proxy

Literal second sound is a temperature and entropy wave in superfluid helium, and it is not in these audio files. What was measured is the collective mode Jacob pointed at with that analogy, namely whether nine frequency bands from 30 Hz to 11 kHz move together as one shared envelope structure. The method is identical to the DESENSITIZE run, with the same bands, the same silence gate, and the same shuffled null, so the numbers are directly comparable across albums. Group-delay dispersion saturated on DESENSITIZE and on noise alike, so it is reported in the data file as a dead proxy and it is not interpreted here.

| track | collective PC1 | excess over null | envelope MI bits | envelope PLV | PAC low to high | flux coherence | modulation peak Hz | coherence time s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 DIAGNOSTIC OVERLOAD | 0.545 | 0.431 | 0.341 | 0.226 | 0.00199 | 0.292 | 4.20 | 6.04 |
| 02 DIGITAL HOUSE OF CARDS | 0.504 | 0.389 | 0.282 | 0.205 | 0.00108 | 0.421 | 4.60 | 2.11 |
| 03 HOW TO LOVE | 0.409 | 0.295 | 0.158 | 0.171 | 0.00099 | 0.337 | 7.35 | 3.76 |
| 04 MONASTERY | 0.356 | 0.242 | 0.170 | 0.212 | 0.00125 | 0.262 | 4.80 | 0.93 |
| 05 OFFLINE | 0.413 | 0.299 | 0.198 | 0.202 | 0.00138 | 0.393 | 7.00 | 0.51 |
| 06 LYRICAL DOOM | 0.479 | 0.365 | 0.265 | 0.246 | 0.00073 | 0.458 | 0.55 | 0.95 |
| 07 USER & MACHINE | 0.498 | 0.384 | 0.246 | 0.234 | 0.00060 | 0.393 | 4.67 | 1.39 |
| 08 DECEPTIVE PERCEPTIONS | 0.421 | 0.308 | 0.231 | 0.234 | 0.00131 | 0.396 | 6.80 | 2.39 |
| 09 GHOST RIOTS | 0.519 | 0.404 | 0.279 | 0.208 | 0.00041 | 0.419 | 6.35 | 2.11 |
| 10 ANGER MANAGEMENT | 0.481 | 0.366 | 0.239 | 0.190 | 0.00037 | 0.348 | 0.31 | 7.11 |
| 11 GEOMETRY OF BELIEF | 0.348 | 0.234 | 0.148 | 0.189 | 0.00054 | 0.341 | 3.60 | 0.07 |
| 12 TIMETABLE | 0.432 | 0.317 | 0.301 | 0.260 | 0.00493 | 0.413 | 2.42 | 0.91 |
| 13 ZERO DAY | 0.462 | 0.347 | 0.239 | 0.212 | 0.00079 | 0.425 | 4.50 | 1.18 |
| 14 ARTIFICIAL INSTRUMENTS | 0.480 | 0.367 | 0.251 | 0.224 | 0.00115 | 0.326 | 7.20 | 27.59 |

The strongest collective mode in this set is 01 DIAGNOSTIC OVERLOAD at a PC1 share of 0.545. The weakest collective mode is 11 GEOMETRY OF BELIEF at 0.348, and even the weakest file sits far above its shuffled null. The loudest master by integrated loudness is 06 LYRICAL DOOM at -8.38 LUFS. The quietest master is 07 USER & MACHINE at -19.84 LUFS. The highest true peak is 06 LYRICAL DOOM at 2.06 dBTP, which means the decoded audio overshoots full scale between samples and will clip on some playback chains and after lossy re-encoding. Track 14, ARTIFICIAL INSTRUMENTS, is the longest track on the album at 14:22, and its collective coherence time of 27.59 seconds is by far the longest on the album, with the next longest being 7.11 seconds on 10 ANGER MANAGEMENT.

## Comparison with DESENSITIZE, stated as measurement and then as inference

[Measured] The DESENSITIZE median collective PC1 share was 0.621 across 44 files. The INTERNALISM median is 0.470. The DESENSITIZE median shared envelope information was 0.4022 bits. The INTERNALISM median is 0.243 bits. The DESENSITIZE median collective coherence time was 7.593 seconds. The INTERNALISM median is 1.75 seconds. The DESENSITIZE median flux coherence was 0.3074. The INTERNALISM median is 0.393, which is higher.

[Inference] The lower global PC1 and the much shorter coherence time do not mean these tracks move together less. They mean the collective mode is being measured across five to fourteen minutes of sectional long-form music instead of across a three to six minute song, so sections that each move as one mode average against each other in a single global number. The higher flux coherence supports that reading, because the bands still attack together even when their long envelopes diverge. A windowed collective-mode measurement, computed in thirty-second windows and then summarized, is the honest next instrument for long-form work, and the global number should be read as a lower bound until that instrument exists.

## What the rerun confirms, corrects, and leaves open

[Measured] USER & MACHINE is again the quiet outlier at -19.84 LUFS with a true peak of -4.99 dBTP, far below every other master on the album. That confirms the earlier synthesis, which called it the album's quiet outlier on RMS evidence alone, and the new loudness measurement makes the same point in standardized units. LYRICAL DOOM is the loudest master at -8.38 LUFS and it also carries the highest true peak at 2.06 dBTP, so the loudest track is also the one most exposed to inter-sample clipping.

[Measured] The whole-track key estimator returned A minor or F major for most tracks, while the earlier windowed analysis placed the album in flat-side minor keys centered on F minor. That disagreement is the documented relative-major and relative-minor confusion operating on music that deliberately toggles its third and drifts its tonic inside one collection. The rerun therefore does not overturn the earlier harmony reading. It demonstrates, on Jacob's own album, why a single whole-track key label is the wrong instrument for this music.

[Measured] Several tempo estimates landed at exactly half the earlier grid values, including 68.0 where the earlier synthesis measured 136.0 and 71.8 where it measured 143.6. Half-time ambiguity is structural in autocorrelation tempo estimation, and the earlier grid-verified values stand. GHOST RIOTS again measured fastest at 184.6 BPM and GEOMETRY OF BELIEF again measured slowest among the full-tempo readings at 107.7 BPM, so the album's two tempo landmarks survived the rerun unchanged.

[Measured] ARTIFICIAL INSTRUMENTS measured a collective PC1 share of 0.480, a sub-bass energy share of 0.867 that is second only to TIMETABLE at 0.943, a vocal-band proxy share of 0.029, and a segment dynamic range of 12.82 dB. Its PC1 loadings are negative in the sub and bass bands and positive in the upper bands, which means its collective mode is a slow trade-off between low energy and upper energy rather than all bands rising together. [Inference] That trade-off, together with a coherence time of 27.59 seconds, is consistent with the earlier synthesis description of the closer ending on a long near-sine sub-bass passage, because a slow low-versus-upper exchange is exactly what a global collective-mode measurement would register on such a track. The median coherence time for the album remains short at 1.75 seconds even with this outlier included, because a median does not move for one extreme track.

[Inference] GEOMETRY OF BELIEF has the weakest global collective mode on the album at 0.348 and the shortest coherence time at 0.07 seconds. The earlier synthesis described it as sustained pressure with pothole dips and the narrowest dynamic range on the album. A track that never lets its envelope settle into one shared shape will read exactly this way in a global collective-mode measurement, so the two descriptions are consistent rather than contradictory.

## Band shares and spectrum

| track | sub 20-60 share | bass 60-120 share | vocal-band 500-4000 share (proxy) | spectral tilt dB per octave | self-similarity p95 |
|---|---:|---:|---:|---:|---:|
| 01 DIAGNOSTIC OVERLOAD | 0.560 | 0.141 | 0.087 | -5.25 | 0.972 |
| 02 DIGITAL HOUSE OF CARDS | 0.513 | 0.097 | 0.207 | -4.74 | 0.935 |
| 03 HOW TO LOVE | 0.491 | 0.094 | 0.230 | -4.49 | 0.957 |
| 04 MONASTERY | 0.592 | 0.093 | 0.165 | -3.39 | 0.935 |
| 05 OFFLINE | 0.515 | 0.102 | 0.175 | -4.04 | 0.964 |
| 06 LYRICAL DOOM | 0.516 | 0.100 | 0.192 | -4.73 | 0.969 |
| 07 USER & MACHINE | 0.566 | 0.107 | 0.184 | -3.81 | 0.964 |
| 08 DECEPTIVE PERCEPTIONS | 0.876 | 0.051 | 0.026 | -3.47 | 0.976 |
| 09 GHOST RIOTS | 0.467 | 0.108 | 0.238 | -4.82 | 0.937 |
| 10 ANGER MANAGEMENT | 0.540 | 0.093 | 0.224 | -4.15 | 0.951 |
| 11 GEOMETRY OF BELIEF | 0.566 | 0.106 | 0.150 | -3.44 | 0.950 |
| 12 TIMETABLE | 0.943 | 0.034 | 0.003 | -2.31 | 0.985 |
| 13 ZERO DAY | 0.554 | 0.092 | 0.185 | -4.38 | 0.950 |
| 14 ARTIFICIAL INSTRUMENTS | 0.867 | 0.067 | 0.029 | -3.15 | 0.977 |

Band shares are pie arithmetic. They state where the energy sits, and they do not state what produced the energy. The vocal-band share is not a vocal measurement, because synths, bass harmonics, and noise occupy the same frequencies. Self-similarity here compares thirty-second band-energy vectors, so a high value means sections share a spectral balance, and it does not prove that any audio was copied or repeated.

## Honest limits of this rerun

No stems were separated, so nothing here attributes energy to individual instruments or voices. No transcription was run, so nothing here claims what the lyrics say. Key and tempo are estimates with documented failure modes, and both failure modes fired on this material. The collective-mode numbers are global across whole long-form tracks, so they are lower bounds on local coupling rather than measures of it. Loudness and true peak are the strongest numbers in this report because they rest on a published standard. The tail-silence value for track 14 is corrected for the analysis frame width, because the first pass used a nominal ten-millisecond frame for frames that are actually 9.977 milliseconds long and produced a negative tail value, and the corrected value of 0.13 seconds is the one reported here and in the data file. The data file beside this report carries every measured value, every file hash, and the method note, so any number here can be checked against its source.

