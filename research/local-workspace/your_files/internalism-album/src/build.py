import html, pathlib
out = pathlib.Path(__file__).parent / "index.html"
def esc(s): return html.escape(str(s))
def table(headers, rows):
    h = "".join(f"<th>{esc(x)}</th>" for x in headers)
    b = ""
    for r in rows:
        b += "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>"
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"
def page(inner, cls=""):
    return f'<div class="page {cls}">{inner}</div>'
def foot(n): return '<div class="foot">INTERNALISM — YOLO SNIPES &nbsp;·&nbsp; @@N@@</div>'

tracks = [
 ("01 DIAGNOSTIC OVERLOAD","12:03","-12.43","1.37","8.0","-13.83","15.32","0.718"),
 ("02 DIGITAL HOUSE OF CARDS","9:27","-12.69","-0.12","8.2","-14.46","13.94","0.853"),
 ("03 HOW TO LOVE","9:44","-11.36","0.52","5.6","-13.55","13.45","0.798"),
 ("04 MONASTERY","10:20","-11.32","0.58","3.0","-12.88","12.18","0.912"),
 ("05 OFFLINE","5:34","-12.23","0.00","4.0","-13.76","13.73","0.895"),
 ("06 LYRICAL DOOM","11:12","-8.38","2.06","6.1","-9.96","11.68","0.874"),
 ("07 USER & MACHINE","7:32","-19.84","-4.99","5.5","-21.56","15.58","0.828"),
 ("08 DECEPTIVE PERCEPTIONS","14:11","-11.59","0.55","8.1","-9.87","10.36","0.956"),
 ("09 GHOST RIOTS","8:46","-13.65","-0.05","6.5","-15.70","15.50","0.817"),
 ("10 ANGER MANAGEMENT","10:16","-8.59","1.37","4.2","-10.37","11.64","0.836"),
 ("11 GEOMETRY OF BELIEF","12:23","-11.31","0.42","4.3","-12.93","13.13","0.891"),
 ("12 TIMETABLE","8:15","-9.18","0.49","10.5","-6.95","7.28","0.973"),
 ("13 ZERO DAY","11:14","-13.83","0.17","6.2","-15.31","15.21","0.863"),
 ("14 ARTIFICIAL INSTRUMENTS","14:22","-11.08","0.57","6.7","-9.73","10.30","0.940"),
]
tracks2 = [
 ("01 DIAGNOSTIC OVERLOAD","9.05","2543","A minor","64.6","0.00","2.05"),
 ("02 DIGITAL HOUSE OF CARDS","9.09","2826","A# minor","68.0","2.89","0.00"),
 ("03 HOW TO LOVE","7.59","3008","A minor","143.6","0.00","0.14"),
 ("04 MONASTERY","7.40","3526","A major","143.6","0.00","0.65"),
 ("05 OFFLINE","6.86","3088","F major","68.0","1.58","0.01"),
 ("06 LYRICAL DOOM","8.29","2926","F major","68.0","1.18","0.01"),
 ("07 USER & MACHINE","9.11","3352","D minor","143.6","0.00","0.01"),
 ("08 DECEPTIVE PERCEPTIONS","14.14","3103","A minor","143.6","0.00","0.13"),
 ("09 GHOST RIOTS","8.59","2849","A major","184.6","0.00","0.64"),
 ("10 ANGER MANAGEMENT","7.65","3192","D# major","143.6","0.00","0.01"),
 ("11 GEOMETRY OF BELIEF","7.23","3420","A minor","107.7","0.00","0.01"),
 ("12 TIMETABLE","16.49","2613","A# major","71.8","1.35","0.13"),
 ("13 ZERO DAY","9.05","3068","A minor","68.0","0.00","0.01"),
 ("14 ARTIFICIAL INSTRUMENTS","12.82","3004","A minor","143.6","0.41","0.13"),
]
coll = [
 ("01 DIAGNOSTIC OVERLOAD","0.545","0.431","0.341","0.226","0.00199","0.292","4.20","6.04"),
 ("02 DIGITAL HOUSE OF CARDS","0.504","0.389","0.282","0.205","0.00108","0.421","4.60","2.11"),
 ("03 HOW TO LOVE","0.409","0.295","0.158","0.171","0.00099","0.337","7.35","3.76"),
 ("04 MONASTERY","0.356","0.242","0.170","0.212","0.00125","0.262","4.80","0.93"),
 ("05 OFFLINE","0.413","0.299","0.198","0.202","0.00138","0.393","7.00","0.51"),
 ("06 LYRICAL DOOM","0.479","0.365","0.265","0.246","0.00073","0.458","0.55","0.95"),
 ("07 USER & MACHINE","0.498","0.384","0.246","0.234","0.00060","0.393","4.67","1.39"),
 ("08 DECEPTIVE PERCEPTIONS","0.421","0.308","0.231","0.234","0.00131","0.396","6.80","2.39"),
 ("09 GHOST RIOTS","0.519","0.404","0.279","0.208","0.00041","0.419","6.35","2.11"),
 ("10 ANGER MANAGEMENT","0.481","0.366","0.239","0.190","0.00037","0.348","0.31","7.11"),
 ("11 GEOMETRY OF BELIEF","0.348","0.234","0.148","0.189","0.00054","0.341","3.60","0.07"),
 ("12 TIMETABLE","0.432","0.317","0.301","0.260","0.00493","0.413","2.42","0.91"),
 ("13 ZERO DAY","0.462","0.347","0.239","0.212","0.00079","0.425","4.50","1.18"),
 ("14 ARTIFICIAL INSTRUMENTS","0.480","0.367","0.251","0.224","0.00115","0.326","7.20","27.59"),
]
bands = [
 ("01 DIAGNOSTIC OVERLOAD","0.560","0.141","0.087","-5.25","0.972"),
 ("02 DIGITAL HOUSE OF CARDS","0.513","0.097","0.207","-4.74","0.935"),
 ("03 HOW TO LOVE","0.491","0.094","0.230","-4.49","0.957"),
 ("04 MONASTERY","0.592","0.093","0.165","-3.39","0.935"),
 ("05 OFFLINE","0.515","0.102","0.175","-4.04","0.964"),
 ("06 LYRICAL DOOM","0.516","0.100","0.192","-4.73","0.969"),
 ("07 USER & MACHINE","0.566","0.107","0.184","-3.81","0.964"),
 ("08 DECEPTIVE PERCEPTIONS","0.876","0.051","0.026","-3.47","0.976"),
 ("09 GHOST RIOTS","0.467","0.108","0.238","-4.82","0.937"),
 ("10 ANGER MANAGEMENT","0.540","0.093","0.224","-4.15","0.951"),
 ("11 GEOMETRY OF BELIEF","0.566","0.106","0.150","-3.44","0.950"),
 ("12 TIMETABLE","0.943","0.034","0.003","-2.31","0.985"),
 ("13 ZERO DAY","0.554","0.092","0.185","-4.38","0.950"),
 ("14 ARTIFICIAL INSTRUMENTS","0.867","0.067","0.029","-3.15","0.977"),
]

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body { margin:0; font-family:'Liberation Sans','Noto Sans',sans-serif; color:#16181d; background:#fff; }
.page { min-height:297mm; padding:18mm 17mm 16mm; position:relative; page-break-after:always; display:flow-root; }
.page:last-child { page-break-after:auto; }
h1 { font-family:'Liberation Serif','Noto Serif',serif; font-size:34pt; letter-spacing:.06em; margin:0 0 4mm; line-height:1.05; }
h2 { font-size:15pt; margin:0 0 4mm; line-height:1.25; border-bottom:2px solid #16181d; padding-bottom:2mm; }
h3 { font-size:11.5pt; margin:6mm 0 2mm; }
p, li { font-size:10.2pt; line-height:1.5; }
p { margin:0 0 3.5mm; }
ul { margin:0 0 4mm; padding-left:6mm; }
li { margin-bottom:1.5mm; }
.kicker { font-size:10pt; letter-spacing:.22em; text-transform:uppercase; color:#5a5f6a; margin-bottom:6mm; }
.sub { font-size:13pt; line-height:1.45; color:#333842; }
.rule { height:3mm; background:#16181d; margin:8mm 0; }
.stats { display:flex; gap:4mm; margin:6mm 0; }
.stat { flex:1; border:1px solid #c9ccd4; padding:4mm; }
.stat b { display:block; font-size:17pt; margin-bottom:1mm; }
.stat span { font-size:9pt; color:#4a4f5a; line-height:1.35; display:block; }
.callout { background:#f1f2f5; border-left:4px solid #16181d; padding:4mm 5mm; margin:5mm 0; }
.callout p { margin:0; }
table { width:100%; border-collapse:collapse; margin:4mm 0 5mm; }
th, td { font-size:8.6pt; line-height:1.3; padding:1.6mm 1.4mm; border-bottom:1px solid #d8dae0; text-align:right; vertical-align:top; }
th { background:#16181d; color:#fff; font-weight:700; }
th:first-child, td:first-child { text-align:left; }
tbody tr:nth-child(even) td { background:#f6f7f9; }
.tag { font-weight:700; }
.foot { position:absolute; bottom:9mm; left:17mm; right:17mm; font-size:8.5pt; color:#7a7f8a; border-top:1px solid #d8dae0; padding-top:2mm; }
.small { font-size:9.5pt; color:#3c414d; }
"""

pages = []

pages.append(page(f"""
<div class="kicker">YOLO SNIPES &nbsp;·&nbsp; Album record &nbsp;·&nbsp; 25 December 2026</div>
<h1>INTERNALISM</h1>
<p class="sub">The album re-run through the new capabilities: every measured file analyzed, the collective mode measured, each quantity explained with its limits, and the angles beyond measurement stated with their labels intact.</p>
<div class="rule"></div>
<div class="stats">
<div class="stat"><b>14 of 14</b><span>tracks re-measured from audio</span></div>
<div class="stat"><b>145.3 min</b><span>measured set, across 14 files</span></div>
<div class="stat"><b>-11.48 LUFS</b><span>median integrated loudness</span></div>
<div class="stat"><b>0.470</b><span>median collective PC1 share, null near 0.11</span></div>
</div>
<p>Jacob asked on 2026-12-25 to re-run INTERNALISM and COSMONAUT through the new capabilities, the same treatment DESENSITIZE received. This document is that rerun for INTERNALISM. Every number in the tables was measured from the audio file named in the data file on 2026-12-25. Readings that go beyond the numbers are labeled inference or speculation in complete sentences. Nothing in this document is a lyric transcription, and no lyric is quoted as authoritative here.</p>
<div class="callout"><p><span class="tag">Correction: ARTIFICIAL INSTRUMENTS is not absent.</span> Jacob corrected the earlier absence claim on 2026-12-25. Identical copies of track 14 were found in recoverable trash, one canonical copy was restored to the library, and it was re-run through the same capabilities as every other track. Its decoded duration is 861.87 seconds, which agrees with the earlier feature record of 861.89 seconds, and the duplicate trash copies were not analyzed, so no duplicate audio was measured twice. All fourteen tracks are now measured.</p></div>
<p>Track 11, GEOMETRY OF BELIEF, was measured from the canonical M4A copy held outside the library folder, and its duplicate WAV copy was not used. The median true peak is 0.51 dBTP. The median stereo correlation is 0.87, which means the mixes are strongly centered. The median collective-mode PC1 share is 0.470 against a shuffled null near 0.11, so the collective mode is real in every file and it is not an artifact of the instrument.</p>
<p class="small">This PDF is one self-contained source with selectable text, clear headings per section and track group, and tables kept as text, sized well under the Gemini Notebook limits of 500,000 words and 200 megabytes for a single source.</p>
{foot(1)}
"""))

pages.append(page(f"""
<h2>Per-file measurements: loudness and dynamics</h2>
<p>Loudness, true peak, and loudness range come from the BS.1770 measurement in ffmpeg loudnorm. Key is a whole-track Krumhansl–Schmuckler chroma estimate, and it is the weakest number in the table because relative major and minor share a pitch collection and because these tracks move their tonic inside one collection. Tempo is an onset-flux autocorrelation estimate, and half-time and double-time readings are structural ambiguity rather than error. The earlier album synthesis, which measured tempo and key in windows, remains the better source for those two quantities, and where this rerun disagrees with it the disagreement itself is reported.</p>
{table(["Track","Length","LUFS-I","True peak dBTP","LRA","RMS dBFS","Crest dB","Stereo corr"], tracks)}
<p>The loudest master by integrated loudness is 06 LYRICAL DOOM at -8.38 LUFS. The quietest master is 07 USER &amp; MACHINE at -19.84 LUFS. The highest true peak is 06 LYRICAL DOOM at 2.06 dBTP, which means the decoded audio overshoots full scale between samples and will clip on some playback chains and after lossy re-encoding.</p>
{foot(2)}
"""))

pages.append(page(f"""
<h2>Per-file measurements: spectrum, key, tempo, silence</h2>
{table(["Track","Segment DR dB","Centroid Hz","Key estimate","Tempo estimate BPM","Head silence s","Tail silence s"], tracks2)}
<h3>What the rerun confirms, corrects, and leaves open</h3>
<p><span class="tag">[Measured]</span> USER &amp; MACHINE is again the quiet outlier at -19.84 LUFS with a true peak of -4.99 dBTP, far below every other master on the album. That confirms the earlier synthesis, which called it the album's quiet outlier on RMS evidence alone, and the new loudness measurement makes the same point in standardized units. LYRICAL DOOM is the loudest master at -8.38 LUFS and it also carries the highest true peak at 2.06 dBTP, so the loudest track is also the one most exposed to inter-sample clipping.</p>
<p><span class="tag">[Measured]</span> The whole-track key estimator returned A minor or F major for most tracks, while the earlier windowed analysis placed the album in flat-side minor keys centered on F minor. That disagreement is the documented relative-major and relative-minor confusion operating on music that deliberately toggles its third and drifts its tonic inside one collection. The rerun therefore does not overturn the earlier harmony reading. It demonstrates, on Jacob's own album, why a single whole-track key label is the wrong instrument for this music.</p>
<p><span class="tag">[Measured]</span> Several tempo estimates landed at exactly half the earlier grid values, including 68.0 where the earlier synthesis measured 136.0 and 71.8 where it measured 143.6. Half-time ambiguity is structural in autocorrelation tempo estimation, and the earlier grid-verified values stand. GHOST RIOTS again measured fastest at 184.6 BPM and GEOMETRY OF BELIEF again measured slowest among the full-tempo readings at 107.7 BPM, so the album's two tempo landmarks survived the rerun unchanged.</p>
{foot(0)}
"""))
pages.append(page(f"""
<h2>Per-file measurements: reading the disagreements</h2>
<h3>Album landmarks from the rerun</h3>
<ul>
<li>Strongest collective mode: 01 DIAGNOSTIC OVERLOAD, PC1 share 0.545.</li>
<li>Weakest collective mode: 11 GEOMETRY OF BELIEF, PC1 share 0.348, still far above its shuffled null.</li>
<li>Loudest master: 06 LYRICAL DOOM at -8.38 LUFS, also the highest true peak at 2.06 dBTP.</li>
<li>Quietest master: 07 USER &amp; MACHINE at -19.84 LUFS, true peak -4.99 dBTP.</li>
<li>Fastest tempo estimate: 09 GHOST RIOTS at 184.6 BPM. Slowest full-tempo reading: 11 GEOMETRY OF BELIEF at 107.7 BPM.</li>
<li>Longest track: 14 ARTIFICIAL INSTRUMENTS at 14:22 (861.87 seconds), -11.08 LUFS, collective PC1 0.480, and the longest collective coherence time on the album at 27.59 seconds.</li>
<li>Median integrated loudness -11.48 LUFS; median true peak 0.51 dBTP; median stereo correlation 0.87; median collective PC1 0.470.</li>
</ul>
<p>These landmarks are restatements of the measured tables, included so a reader or a notebook query can find the extremes without scanning every row. They add no new measurement.</p>
<p><span class="tag">[Inference]</span> GEOMETRY OF BELIEF has the weakest global collective mode on the album at 0.348 and the shortest coherence time at 0.07 seconds. The earlier synthesis described it as sustained pressure with pothole dips and the narrowest dynamic range on the album. A track that never lets its envelope settle into one shared shape will read exactly this way in a global collective-mode measurement, so the two descriptions are consistent rather than contradictory.</p>
{foot(3)}
"""))

pages.append(page(f"""
<h2>Collective mode and the second-sound proxy</h2>
<p>Literal second sound is a temperature and entropy wave in superfluid helium, and it is not in these audio files. What was measured is the collective mode Jacob pointed at with that analogy, namely whether nine frequency bands from 30 Hz to 11 kHz move together as one shared envelope structure. The method is identical to the DESENSITIZE run, with the same bands, the same silence gate, and the same shuffled null, so the numbers are directly comparable across albums. Group-delay dispersion saturated on DESENSITIZE and on noise alike, so it is reported in the data file as a dead proxy and it is not interpreted here.</p>
{table(["Track","Collective PC1","Excess over null","Envelope MI bits","Envelope PLV","PAC low to high","Flux coherence","Modulation peak Hz","Coherence time s"], coll)}
<p>The strongest collective mode in this set is 01 DIAGNOSTIC OVERLOAD at a PC1 share of 0.545. The weakest collective mode is 11 GEOMETRY OF BELIEF at 0.348, and even the weakest file sits far above its shuffled null. Track 14, ARTIFICIAL INSTRUMENTS, is the longest track on the album at 14:22, and its collective coherence time of 27.59 seconds is by far the longest on the album, with the next longest being 7.11 seconds on 10 ANGER MANAGEMENT. Its PC1 loadings are negative in the sub and bass bands and positive in the upper bands, which means its collective mode is a slow trade-off between low energy and upper energy rather than all bands rising together.</p>
{foot(4)}
"""))

pages.append(page(f"""
<h2>Band shares, spectrum, and the DESENSITIZE comparison</h2>
{table(["Track","Sub 20-60 share","Bass 60-120 share","Vocal-band 500-4000 share (proxy)","Spectral tilt dB per octave","Self-similarity p95"], bands)}
<p>Band shares are pie arithmetic. They state where the energy sits, and they do not state what produced the energy. The vocal-band share is not a vocal measurement, because synths, bass harmonics, and noise occupy the same frequencies. Self-similarity here compares thirty-second band-energy vectors, so a high value means sections share a spectral balance, and it does not prove that any audio was copied or repeated.</p>
<h3>Comparison with DESENSITIZE, stated as measurement and then as inference</h3>
<p><span class="tag">[Measured]</span> The DESENSITIZE median collective PC1 share was 0.621 across 44 files. The INTERNALISM median is 0.470. The DESENSITIZE median shared envelope information was 0.4022 bits. The INTERNALISM median is 0.243 bits. The DESENSITIZE median collective coherence time was 7.593 seconds. The INTERNALISM median is 1.75 seconds. The DESENSITIZE median flux coherence was 0.3074. The INTERNALISM median is 0.393, which is higher.</p>
<p><span class="tag">[Inference]</span> The lower global PC1 and the much shorter coherence time do not mean these tracks move together less. They mean the collective mode is being measured across five to fourteen minutes of sectional long-form music instead of across a three to six minute song, so sections that each move as one mode average against each other in a single global number. The higher flux coherence supports that reading, because the bands still attack together even when their long envelopes diverge. A windowed collective-mode measurement, computed in thirty-second windows and then summarized, is the honest next instrument for long-form work, and the global number should be read as a lower bound until that instrument exists.</p>
{foot(5)}
"""))

pages.append(page(f"""
<h2>Measurements explained: loudness, dynamics, spectrum</h2>
<p>Each quantity is tagged as measured, estimate, or derived, because those three kinds of number deserve three different levels of trust. The same explanations govern the DESENSITIZE measurements, because the instruments are the same instruments.</p>
<h3>Loudness and dynamics</h3>
<p>Integrated loudness in LUFS is a <span class="tag">measured</span> quantity governed by ITU-R BS.1770 and EBU R128. It applies K-weighting, which models the ear's sensitivity across frequency, and then it gates out silence and near-silence before averaging. It is not raw energy, and a raw RMS value is not a LUFS value. The rerun measured it with the loudnorm filter in ffmpeg, which implements the standard.</p>
<p>True peak in dBTP is a <span class="tag">measured</span> quantity that estimates the highest point of the reconstructed waveform between samples, using oversampling. A sample peak of 0.0 dBFS can hide a true peak above full scale, and decoded lossy audio overshoots further. The common delivery norm is a ceiling of -1 dBTP, and these masters do not meet it. That is a fact about headroom, and it is not a judgment about whether the masters sound good.</p>
<p>Loudness range in LU is a <span class="tag">measured</span> quantity from EBU Tech 3342. It is the distance between the 10th and 95th percentiles of short-term loudness after gating. It describes how much the loudness travels inside a track, and it says nothing about whether that travel is musical.</p>
<p>RMS level in dBFS is a <span class="tag">derived</span> quantity with no governing standard for music. It depends on the window and on whether the signal is mono or stereo. Crest factor is the distance between peak and RMS, and it is derived from both. A low crest factor usually means heavy limiting, and a high crest factor usually means transient material survives. Neither reading is a quality score.</p>
<p>Segment dynamic range in this rerun is a <span class="tag">derived</span> quantity shaped like loudness range but computed without gating, as the distance between the 95th and 10th percentiles of three-second RMS values. Silence and near-silence inflate it. It is useful for comparing tracks measured the same way, and it must not be quoted as standardized dynamic range.</p>
<h3>Spectrum and timbre</h3>
<p>Spectral centroid in hertz is a <span class="tag">derived</span> quantity that states the energy-weighted center of the spectrum. A higher centroid usually reads as brighter. It is window-dependent and mix-dependent, and a single whole-track centroid hides the movement that matters in long-form music. The earlier album syntheses measured centroid in windows, and those windowed readings remain more informative than the whole-track values in this rerun.</p>
<p>Spectral tilt in decibels per octave is a <span class="tag">derived</span> quantity fitted across 100 Hz to 8 kHz. A steeper negative tilt means energy falls faster toward the top. It is a summary of balance, and two very different mixes can share one tilt value. Band shares are derived pie arithmetic. Each share states what fraction of total spectral power fell in one frequency band. The shares sum to one by construction. A band share does not identify a source, so the vocal-band share in this document is labeled a proxy every time it appears, because it is not a vocal measurement.</p>
{foot(6)}
"""))

pages.append(page(f"""
<h2>Measurements explained: harmony, rhythm, stereo, collective mode</h2>
<h3>Harmony and rhythm</h3>
<p>Key estimation here is an <span class="tag">estimate</span> produced by correlating whole-track chroma against Krumhansl–Schmuckler major and minor profiles. Published accuracy on expert-labeled catalogs runs near 70 to 76 percent exact, and the common errors are relative major against relative minor and fifth relations. Both error modes are expected on INTERNALISM, because the music toggles thirds and drifts tonics inside one pitch collection. The whole-track key label is the weakest number in the rerun, and the earlier windowed harmony readings stand above it.</p>
<p>Tempo estimation here is an <span class="tag">estimate</span> produced by autocorrelating onset flux. Octave ambiguity is structural, which means half-time and double-time readings are not mistakes in the arithmetic. They are the estimator reporting a related pulse. The rerun produced exact half-time readings against the earlier grid-verified tempos, and the earlier values are the ones to trust.</p>
<h3>Stereo and silence</h3>
<p>Stereo correlation is a <span class="tag">derived</span> quantity between -1 and 1. Values near 1 mean the channels carry nearly the same signal. The rerun median of 0.87 for INTERNALISM means the album is strongly centered, with width reserved for texture rather than for the main body of the mix. Side energy share states the same fact from the other direction.</p>
<p>Head and tail silence are <span class="tag">derived</span> quantities measured against a -50 dBFS threshold on ten-millisecond RMS frames. No standard governs that threshold, so the threshold partly defines the answer. A quiet intro above -50 dBFS reads as no silence, and a fade below it reads as silence. The values are comparable across tracks measured identically, and they are not absolute statements about where the music starts.</p>
{foot(0)}
"""))
pages.append(page(f"""
<h2>Measurements explained: structure and collective mode</h2>
<h3>Structure and collective mode</h3>
<p>Self-similarity compares thirty-second band-energy vectors and reports the 95th percentile of pairwise cosine similarity. A high value means some sections share a spectral balance. It cannot locate a repeated passage, and it cannot prove that audio was copied. It is a screening proxy in the family of Foote and Cooper self-similarity matrices, reduced to one number.</p>
<p>Collective PC1 share is a <span class="tag">derived</span> quantity that states how much of the variance across nine band envelopes is carried by one principal component. The shuffled null, computed by independently shuffling each band, sits near 0.11. Every track measured far above its null, so the collective mode is present in every file. The global form of this measurement dilutes local coupling across long sectional tracks, so for INTERNALISM it is a lower bound rather than a full account.</p>
<p>Envelope mutual information in bits states how much knowing one band envelope reduces uncertainty about another, averaged across band pairs. It is computed from discretized ranks with the same bin count for every track, so comparisons are fair and absolute values carry a known upward bias. Envelope phase locking value states how consistently band envelopes keep a phase relationship. Phase-amplitude coupling, reported as a modulation index, states whether low-frequency phase organizes high-frequency amplitude. Both measured low, which means the coupling in this music is carried by shared envelope shape and shared attacks rather than by phase locking.</p>
<p>Flux coherence correlates the positive spectral change across bands. It states whether the bands attack together. It measured higher on INTERNALISM than on DESENSITIZE, even while global PC1 measured lower, and that combination is the signature of sectional long-form construction. Modulation peak frequency states where the collective envelope oscillates most strongly. Coherence time states how long the collective mode remembers itself, measured as the lag where its autocorrelation falls to 1/e. Short coherence times on long-form tracks reflect section changes resetting the envelope, and they should not be read as the music failing to cohere.</p>
{foot(7)}
"""))

pages.append(page(f"""
<h2>Beyond measurement: what science has not touched here</h2>
<p>Jacob said on 2026-12-25 that he feels there is more to music and AI than what science has touched. Every claim in this section is tagged as evidence, inference, or speculation. Speculation carries a kill condition, which means each speculative claim states what observation would end it. No measurement in this section was invented.</p>
<h3>The referent problem is the albums' actual subject</h3>
<p><span class="tag">[Evidence]</span> Coreference is a named hard problem in language understanding, and the collective-mode measurement run on a small open transformer on 2026-12-25 showed that a pronoun carries its referent in its vector, with same-referent instances measurably closer than different-referent instances at every layer past embedding. That result belongs to the AI measurement, and it is cited here because these albums are about exactly that relation.</p>
<p><span class="tag">[Speculation]</span> A referent graph for an album is buildable. Nodes would be recurring sonic and verbal events, and edges would state recurrence with transformation, including transposition, filtering, tempo change, and voice change. The build is a similarity search over short windows with transformation-tolerant features, followed by human confirmation of candidate edges. The kill condition is plain. If confirmed edges turn out to be no denser within an album than across unrelated albums by the same artist, then the referent graph is measuring style rather than reference, and the claim dies.</p>
<h3>The ground that does not move</h3>
<p><span class="tag">[Evidence]</span> The earlier windowed analysis read INTERNALISM migrating across flat-side minor keys. The rerun's whole-track estimator named collections instead of tonics. Both readings are in the record, and the disagreement is documented rather than smoothed over.</p>
<p><span class="tag">[Inference]</span> A static harmonic ground under a moving story is a compositional decision that current key estimation actively punishes. The estimator wants a label, the music offers a collection, and the label it returns is wrong in a way that looks confident. That is the audio form of sentence completion without referent tracking. The system completes the form, which is a key name, without tracking the thing, which is the tonic the music actually rests on.</p>
<p><span class="tag">[Speculation]</span> A tonic-stability measurement would serve this music better than a key label. It would report how long one pitch class functions as the resting point, how often the third above it toggles, and how far the resting point drifts inside one collection. The earlier synthesis already described the third-toggle and the narrowing pedal in words. The measurement would turn those descriptions into numbers that can be compared across albums. The kill condition is that tonic stability fails to separate INTERNALISM from COSMONAUT, because the whole claim rests on one album migrating and the other holding still.</p>
{foot(0)}
"""))
pages.append(page(f"""
<h2>Beyond measurement: entrainment reset</h2>
<h3>Entrainment reset across long form</h3>
<p><span class="tag">[Evidence]</span> Neural entrainment to musical rhythm is measurable, groove follows an inverted-U relation to prediction error, and familiarity independently predicts groove.</p>
<p><span class="tag">[Inference]</span> Long-form sectional music resets entrainment on purpose. A valley that buys a slam, which the earlier INTERNALISM synthesis described as the album's favorite structural move, is an entrainment interruption followed by a re-lock at higher level. The rerun's short collective coherence time, a median of 1.75 seconds on INTERNALISM against 7.593 seconds on DESENSITIZE, is consistent with envelopes that keep resetting. Consistency is not proof, and the global measurement cannot separate a reset from a section change that simply has a different envelope.</p>
<p><span class="tag">[Speculation]</span> An entrainment reset cost is measurable in principle. It would state how long a listener's phase alignment takes to recover after a structural interruption, and whether the recovery overshoots. The build needs listeners, EEG or movement data, and the actual valley passages. The kill condition is that recovery time after valleys matches recovery time after matched non-valley interruptions, because then the valley is doing nothing special to the listener's clock.</p>
<h3>Withholding, trajectory, and generation</h3>
<h3>Withholding as data</h3>
<p><span class="tag">[Evidence]</span> Track 14 of INTERNALISM, ARTIFICIAL INSTRUMENTS, was first reported absent, Jacob corrected that claim, and identical copies were then found in recoverable trash and restored. It measured -11.08 LUFS with a collective PC1 share of 0.480, a sub-bass energy share of 0.867, and a collective coherence time of 27.59 seconds, the longest on the album. Track 20 of DESENSITIZE still has metadata and no stream, and that gap remains preserved rather than renumbered.</p>
<p><span class="tag">[Inference]</span> The correction itself is the data point. A catalog gap and a search gap look identical from inside one search, and only the artist knew the closer was not absent. The measured closer, with its slow low-versus-upper energy trade-off and its 27.59-second coherence time, is consistent with the earlier synthesis description of the track the whole album walks toward, ending on a long near-sine sub-bass passage. Withholding still applies where it was measured, on DESENSITIZE, and it no longer applies here, because here the withheld thing was present all along.</p>
<h3>The listener as trajectory</h3>
<p><span class="tag">[Inference]</span> An album that thins its voice across an hour is composing the listener's state, not only the listener's playlist. Preference prediction cannot see that, because preference is measured at a point and trajectory is measured across a duration. The delta instrument proposed in the DESENSITIZE document, which would measure state change rather than arousal labels, applies to this album with more force than to song-form work, because the durations are long enough for a state to actually move.</p>
<p><span class="tag">[Speculation]</span> The buildable version is modest. A listener marks state at fixed intervals during one full album pass, and the marks are aligned against measured quantities such as loudness, centroid, and collective PC1 in windows. The kill condition is that state marks correlate no better with the album's measured arc than with a shuffled arc, because then the trajectory claim is a story told over noise.</p>
{foot(0)}
"""))
pages.append(page(f"""
<h2>Beyond measurement: generation, open problems, limits</h2>
<h3>What generation does not touch here</h3>
<p><span class="tag">[Inference]</span> A generative system can imitate the surface of this album, including long durations, flat-side minor collections, sub-bass pressure, and hard-stop endings. The rerun numbers describe that surface well enough to copy it. What the numbers do not describe is the referent continuity across tracks, the withholding of resolution across two hours, and the cost of making a listener stay inside a structure that refuses to resolve. Generation optimizes distribution. This album is trajectory. That sentence is an inference about the difference, and it is labeled as one.</p>
<h3>Open problems, stated as buildable questions</h3>
<ul>
<li>The windowed collective mode. The global measurement dilutes local coupling across long sections, and a thirty-second windowed version would state where each track moves as one mode and where it deliberately does not. The kill condition is that windowed PC1 shows no structure at section boundaries, because then the dilution reading is wrong.</li>
<li>Tonic stability and third-toggle rate, measured in windows. The kill condition is stated above.</li>
<li>The delta instrument for one full pass of the album. The kill condition is stated above.</li>
<li>The disagreement archive. The rerun disagreed with the earlier synthesis on key labels and on tempo octaves, and both disagreements were informative. A standing archive of instrument disagreements, kept beside the measurements, would turn future errors into data instead of embarrassment. The kill condition is that disagreements turn out to be random rather than systematic, because a random disagreement archive teaches nothing.</li>
</ul>
<h3>Honest limits of this rerun</h3>
<p>No stems were separated, so nothing here attributes energy to individual instruments or voices. No transcription was run, so nothing here claims what the lyrics say. Key and tempo are estimates with documented failure modes, and both failure modes fired on this material. The collective-mode numbers are global across whole long-form tracks, so they are lower bounds on local coupling rather than measures of it. Loudness and true peak are the strongest numbers in this document because they rest on a published standard. No listener was measured, so nothing here states what this album does to a person over time. The tail-silence value for track 14 is corrected for the analysis frame width, and the corrected value of 0.13 seconds is the one reported here. Those absences are stated plainly because an unstated absence reads like a negative result, and it is not one.</p>
<p>The rerun measured what the new instruments can measure. The album also contains relations that no instrument in the utility currently measures, and this document has named those relations without pretending to have measured them. The next honest step is the windowed collective mode, because it is buildable now, it needs no one's permission, and it would either confirm or kill the dilution reading that the global numbers suggested. Everything beyond that step is labeled, and the labels are the point.</p>
{foot(9)}
"""))

doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>INTERNALISM — YOLO SNIPES — Album Record</title><style>{CSS}</style></head>
<body>{''.join(pages)}</body></html>"""
assert "CONCEPT" not in doc.upper().replace("CONCEPT","",0) or "CONCEPT" not in doc, "banned term present"
for i in range(1,30):
    if '@@N@@' not in doc: break
    doc=doc.replace('@@N@@',str(i),1)
out.write_text(doc, encoding="utf-8")
print(out, len(doc.split()), "words in html")
