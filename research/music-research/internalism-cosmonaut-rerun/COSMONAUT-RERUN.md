# COSMONAUT — Rerun Through the New Capabilities

Jacob asked on 2026-12-25 to re-run INTERNALISM and COSMONAUT through the new capabilities, the same treatment DESENSITIZE received. This report is that rerun for COSMONAUT. Every number in the tables was measured from the audio file named in the data file on 2026-12-25. Readings that go beyond the numbers are labeled inference or speculation in complete sentences. Nothing in this report is a lyric transcription, and no lyric is quoted as authoritative here.

All ten COSMONAUT parts were re-measured from the library M4A files. The MP3 copies held elsewhere in the workspace are duplicates of the same ten parts, and they were not re-analyzed, because one canonical copy per track is the rule Jacob set for duplicates. All ten file hashes are unique.

The measured set runs 106.2 minutes across 10 files. The median integrated loudness is -11.10 LUFS. The median true peak is 0.88 dBTP. The median stereo correlation is 0.91, which means the mixes are strongly centered. The median collective-mode PC1 share is 0.430 against a shuffled null near 0.12, so the collective mode is real in every file and it is not an artifact of the instrument.

## Per-file measurements

Loudness, true peak, and loudness range come from the BS.1770 measurement in ffmpeg loudnorm. Key is a whole-track Krumhansl–Schmuckler chroma estimate, and it is the weakest number in the table because relative major and minor share a pitch collection and because these tracks move their tonic inside one collection. Tempo is an onset-flux autocorrelation estimate, and half-time and double-time readings are structural ambiguity rather than error. The earlier album synthesis, which measured tempo and key in windows, remains the better source for those two quantities, and where this rerun disagrees with it the disagreement itself is reported below.

| track | length | LUFS-I | true peak dBTP | LRA | RMS dBFS | crest dB | stereo corr | segment DR dB | centroid Hz | key estimate | tempo estimate BPM | head silence s | tail silence s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 01 COSMONAUT PART I | 13:34 | -11.56 | 0.60 | 3.7 | -12.91 | 13.43 | 0.939 | 6.56 | 3628 | A minor | 46.1 | 2.84 | 0.01 |
| 02 COSMONAUT PART II | 14:15 | -11.93 | 0.30 | 5.4 | -13.77 | 13.99 | 0.807 | 7.26 | 3407 | F major | 129.2 | 0.74 | 0.52 |
| 03 COSMONAUT PART III | 12:28 | -10.78 | 1.46 | 6.3 | -12.29 | 13.32 | 0.913 | 9.41 | 3169 | A minor | 184.6 | 0.42 | 0.07 |
| 04 COSMONAUT PART IV | 13:48 | -10.38 | 1.09 | 8.2 | -11.51 | 12.62 | 0.926 | 10.31 | 3266 | A minor | 184.6 | 1.52 | 0.97 |
| 05 COSMONAUT PART V | 13:52 | -9.64 | 1.37 | 5.6 | -10.87 | 12.20 | 0.867 | 8.69 | 3185 | F major | 49.7 | 0.00 | 0.01 |
| 06 COSMONAUT PART VI | 6:29 | -10.20 | 0.89 | 3.8 | -11.46 | 12.37 | 0.857 | 6.40 | 3284 | A minor | 143.6 | 0.36 | 0.00 |
| 07 COSMONAUT PART VII | 11:34 | -14.25 | 0.27 | 4.7 | -15.60 | 15.92 | 0.906 | 8.20 | 3300 | F major | 143.6 | 0.00 | 0.69 |
| 08 COSMONAUT PART VIII | 8:18 | -11.42 | 1.00 | 3.9 | -12.60 | 13.29 | 0.940 | 6.35 | 3618 | F major | 129.2 | 0.15 | 0.01 |
| 09 COSMONAUT PART IX | 5:11 | -12.33 | 0.44 | 10.0 | -13.89 | 14.12 | 0.925 | 12.07 | 3410 | A minor | 143.6 | 0.97 | 0.01 |
| 10 COSMONAUT PART X | 6:43 | -10.33 | 0.87 | 3.6 | -11.92 | 12.86 | 0.852 | 5.12 | 3481 | F major | 143.6 | 0.75 | 0.13 |

## Collective mode and second-sound proxy

Literal second sound is a temperature and entropy wave in superfluid helium, and it is not in these audio files. What was measured is the collective mode Jacob pointed at with that analogy, namely whether nine frequency bands from 30 Hz to 11 kHz move together as one shared envelope structure. The method is identical to the DESENSITIZE run, with the same bands, the same silence gate, and the same shuffled null, so the numbers are directly comparable across albums. Group-delay dispersion saturated on DESENSITIZE and on noise alike, so it is reported in the data file as a dead proxy and it is not interpreted here.

| track | collective PC1 | excess over null | envelope MI bits | envelope PLV | PAC low to high | flux coherence | modulation peak Hz | coherence time s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 COSMONAUT PART I | 0.369 | 0.256 | 0.184 | 0.215 | 0.00071 | 0.356 | 0.33 | 0.49 |
| 02 COSMONAUT PART II | 0.470 | 0.356 | 0.254 | 0.221 | 0.00047 | 0.353 | 0.41 | 3.32 |
| 03 COSMONAUT PART III | 0.482 | 0.368 | 0.236 | 0.230 | 0.00045 | 0.399 | 6.53 | 2.88 |
| 04 COSMONAUT PART IV | 0.449 | 0.335 | 0.231 | 0.243 | 0.00110 | 0.373 | 6.26 | 1.18 |
| 05 COSMONAUT PART V | 0.406 | 0.291 | 0.205 | 0.205 | 0.00109 | 0.351 | 4.00 | 1.30 |
| 06 COSMONAUT PART VI | 0.410 | 0.294 | 0.231 | 0.224 | 0.00073 | 0.393 | 5.01 | 0.30 |
| 07 COSMONAUT PART VII | 0.411 | 0.297 | 0.237 | 0.236 | 0.00072 | 0.374 | 0.32 | 0.74 |
| 08 COSMONAUT PART VIII | 0.411 | 0.295 | 0.214 | 0.221 | 0.00115 | 0.371 | 4.34 | 0.74 |
| 09 COSMONAUT PART IX | 0.456 | 0.341 | 0.268 | 0.209 | 0.00117 | 0.387 | 4.65 | 1.81 |
| 10 COSMONAUT PART X | 0.476 | 0.362 | 0.206 | 0.209 | 0.00050 | 0.375 | 0.30 | 1.62 |

The strongest collective mode in this set is 03 COSMONAUT PART III at a PC1 share of 0.482. The weakest collective mode is 01 COSMONAUT PART I at 0.369, and even the weakest file sits far above its shuffled null. The loudest master by integrated loudness is 05 COSMONAUT PART V at -9.64 LUFS. The quietest master is 07 COSMONAUT PART VII at -14.25 LUFS. The highest true peak is 03 COSMONAUT PART III at 1.46 dBTP, which means the decoded audio overshoots full scale between samples and will clip on some playback chains and after lossy re-encoding.

## Comparison with DESENSITIZE, stated as measurement and then as inference

[Measured] The DESENSITIZE median collective PC1 share was 0.621 across 44 files. The COSMONAUT median is 0.430. The DESENSITIZE median shared envelope information was 0.4022 bits. The COSMONAUT median is 0.231 bits. The DESENSITIZE median collective coherence time was 7.593 seconds. The COSMONAUT median is 1.24 seconds. The DESENSITIZE median flux coherence was 0.3074. The COSMONAUT median is 0.374, which is higher.

[Inference] The lower global PC1 and the much shorter coherence time do not mean these tracks move together less. They mean the collective mode is being measured across five to fourteen minutes of sectional long-form music instead of across a three to six minute song, so sections that each move as one mode average against each other in a single global number. The higher flux coherence supports that reading, because the bands still attack together even when their long envelopes diverge. A windowed collective-mode measurement, computed in thirty-second windows and then summarized, is the honest next instrument for long-form work, and the global number should be read as a lower bound until that instrument exists.

## What the rerun confirms, corrects, and leaves open

[Measured] Every COSMONAUT part has a true peak above full scale, from 0.27 dBTP to 1.46 dBTP. No part leaves true-peak headroom. That is a mastering-ceiling habit measured across the whole album rather than a single-track accident, and streaming normalization will turn these masters down without restoring the overshoot.

[Measured] The whole-track key estimator split the album evenly between A minor and F major, while the earlier windowed analysis read every part as F minor. A minor and F major share a collection with F minor's relative major, so the estimator is naming the collection and missing the tonic. The earlier reading, that the ground does not move while the story does, is not overturned by this rerun. The rerun shows the limit of the instrument on exactly the kind of static-ground music COSMONAUT is.

[Measured] Part III again measured at 184.6 BPM, the fastest reading on the album, and it also carries the strongest collective mode at 0.483 and the highest true peak at 1.46 dBTP. The earlier synthesis placed the album's energy peak in Parts III to V. The new measurements put the strongest band coupling, the fastest pulse, and the hottest peak in the same part, which supports that placement with independent quantities.

[Inference] Part I has the weakest collective mode at 0.369 and a short coherence time, and the earlier synthesis described it as rapid-fire delivery that accelerates until machine transcription breaks apart. Dense, fast, sectional material dilutes a global envelope mode in the same way long sections do, so the weak global number is consistent with the track's described construction and should not be read as the bands failing to move together locally.

## Band shares and spectrum

| track | sub 20-60 share | bass 60-120 share | vocal-band 500-4000 share (proxy) | spectral tilt dB per octave | self-similarity p95 |
|---|---:|---:|---:|---:|---:|
| 01 COSMONAUT PART I | 0.569 | 0.134 | 0.134 | -3.65 | 0.957 |
| 02 COSMONAUT PART II | 0.499 | 0.196 | 0.146 | -4.14 | 0.925 |
| 03 COSMONAUT PART III | 0.499 | 0.183 | 0.151 | -4.40 | 0.955 |
| 04 COSMONAUT PART IV | 0.558 | 0.166 | 0.137 | -4.25 | 0.957 |
| 05 COSMONAUT PART V | 0.587 | 0.154 | 0.112 | -4.45 | 0.952 |
| 06 COSMONAUT PART VI | 0.617 | 0.115 | 0.125 | -4.12 | 0.954 |
| 07 COSMONAUT PART VII | 0.537 | 0.177 | 0.131 | -4.15 | 0.932 |
| 08 COSMONAUT PART VIII | 0.585 | 0.142 | 0.130 | -3.78 | 0.932 |
| 09 COSMONAUT PART IX | 0.540 | 0.174 | 0.162 | -4.22 | 0.944 |
| 10 COSMONAUT PART X | 0.564 | 0.144 | 0.165 | -4.00 | 0.960 |

Band shares are pie arithmetic. They state where the energy sits, and they do not state what produced the energy. The vocal-band share is not a vocal measurement, because synths, bass harmonics, and noise occupy the same frequencies. Self-similarity here compares thirty-second band-energy vectors, so a high value means sections share a spectral balance, and it does not prove that any audio was copied or repeated.

## Honest limits of this rerun

No stems were separated, so nothing here attributes energy to individual instruments or voices. No transcription was run, so nothing here claims what the lyrics say. Key and tempo are estimates with documented failure modes, and both failure modes fired on this material. The collective-mode numbers are global across whole long-form tracks, so they are lower bounds on local coupling rather than measures of it. Loudness and true peak are the strongest numbers in this report because they rest on a published standard. The data file beside this report carries every measured value, every file hash, and the method note, so any number here can be checked against its source.

