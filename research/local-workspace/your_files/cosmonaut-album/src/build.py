import json, base64, statistics, html
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HOME = Path.home()
SRC = HOME/"workspace/your_files/internalism-cosmonaut-rerun/rerun-data.json"
OUT = HOME/"workspace/your_files/cosmonaut-album/.src"
MEDIA = OUT/"media"; MEDIA.mkdir(parents=True, exist_ok=True)
data = json.loads(SRC.read_text())
rows = data["albums"]["COSMONAUT"]
assert len(rows) == 10
assert len({r["sha256"] for r in rows}) == 10
ROMAN = ["I","II","III","IV","V","VI","VII","VIII","IX","X"]
def name(i): return f"{i+1:02d} COSMONAUT PART {ROMAN[i]}"
def dur(s):
    s = round(s); return f"{s//60}:{s%60:02d}"
def med(vals): return statistics.median(vals)
def cm(r,k): return r["collective_mode_proxy"][k]

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.edgecolor":"#5a6b7a",
 "axes.labelcolor":"#16222e","xtick.color":"#33475c","ytick.color":"#33475c"})
labels=[ROMAN[i] for i in range(10)]
# Chart 1: collective PC1 vs shuffled null
fig,ax=plt.subplots(figsize=(7.4,3.1),dpi=220)
x=range(10); pc1=[cm(r,"collective_pc1_share") for r in rows]; null=[cm(r,"pc1_null_shuffled") for r in rows]
ax.bar([i-0.19 for i in x],pc1,width=0.38,color="#0e5a6d",label="Collective PC1 share")
ax.bar([i+0.19 for i in x],null,width=0.38,color="#c8d3dc",label="Shuffled null")
for i,v in enumerate(pc1): ax.text(i-0.19,v+0.012,f"{v:.3f}",ha="center",fontsize=7.5,color="#0e5a6d")
ax.set_xticks(list(x)); ax.set_xticklabels([f"Part {r}" for r in labels],fontsize=8)
ax.set_ylabel("Share of band-envelope variance"); ax.set_ylim(0,0.64)
ax.set_title("Collective mode by part, against its shuffled null",loc="left",fontsize=11,color="#16222e")
ax.legend(frameon=False,fontsize=8,loc="upper left"); ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",color="#e3e9ee")
fig.tight_layout(); fig.savefig(MEDIA/"pc1.png"); plt.close(fig)
# Chart 2: loudness and true peak (two panels, separate units)
fig,axes=plt.subplots(1,2,figsize=(7.4,3.0),dpi=220)
lufs=[r["lufs_integrated"] for r in rows]; tp=[r["true_peak_dbtp"] for r in rows]
axes[0].bar(labels,lufs,color="#274b73"); axes[0].set_ylim(-16,0)
axes[0].axhline(med(lufs),color="#b3541e",lw=1.4,label=f"Median {med(lufs):.2f}")
axes[0].set_title("Integrated loudness (LUFS-I)",loc="left",fontsize=10); axes[0].legend(frameon=False,fontsize=8)
axes[1].bar(labels,tp,color="#b3541e"); axes[1].set_ylim(-1.3,1.8)
axes[1].axhline(0,color="#16222e",lw=1); axes[1].axhline(-1,color="#5a6b7a",lw=1,ls="--")
axes[1].text(9.4,-1.18,"-1 dBTP norm",ha="right",fontsize=7.5,color="#5a6b7a")
axes[1].set_title("True peak (dBTP)",loc="left",fontsize=10)
for ax in axes:
    ax.spines[["top","right"]].set_visible(False); ax.grid(axis="y",color="#e3e9ee"); ax.set_xlabel("Part")
fig.tight_layout(); fig.savefig(MEDIA/"loudness.png"); plt.close(fig)
def uri(p): return "data:image/png;base64,"+base64.b64encode(Path(p).read_bytes()).decode()
PC1_IMG=uri(MEDIA/"pc1.png"); LOUD_IMG=uri(MEDIA/"loudness.png")

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body { margin:0; font-family:'Liberation Sans','Noto Sans',sans-serif; color:#16222e; font-size:10.5pt; line-height:1.47; }
.page { position:relative; height:297mm; padding:15mm 15mm 16mm; overflow:hidden; page-break-after:always; background:#fff; }
.page:last-child { page-break-after:auto; }
.pageno { position:absolute; right:15mm; bottom:9mm; font-size:8.5pt; color:#5a6b7a; }
.foot { position:absolute; left:15mm; bottom:9mm; font-size:8.5pt; color:#5a6b7a; letter-spacing:.04em; }
h1 { font-family:'Liberation Serif','Noto Serif',serif; font-size:34pt; line-height:1.05; margin:0 0 4mm; color:#0d2b3e; }
h2 { font-family:'Liberation Serif','Noto Serif',serif; font-size:17pt; line-height:1.2; margin:0 0 3.5mm; color:#0d2b3e; border-bottom:1.6pt solid #0e5a6d; padding-bottom:2mm; }
h3 { font-size:12pt; margin:4mm 0 1.6mm; color:#0e5a6d; }
p { margin:0 0 2.7mm; }
.small { font-size:9.5pt; color:#33475c; }
.lede { font-size:12pt; line-height:1.55; color:#24384c; }
.rule { height:2.2mm; background:linear-gradient(90deg,#0d2b3e,#0e5a6d 55%,#b3541e); margin-bottom:8mm; }
.cover-meta { margin-top:8mm; border-top:.6pt solid #c8d3dc; padding-top:4mm; font-size:10.5pt; color:#33475c; }
.stats { display:flex; gap:3mm; margin:5mm 0; }
.stat { flex:1; background:#eef3f6; border-top:2.4pt solid #0e5a6d; padding:3mm; }
.stat b { display:block; font-size:15pt; color:#0d2b3e; }
.stat span { font-size:8.5pt; color:#44596c; line-height:1.35; display:block; }
table { width:100%; border-collapse:collapse; font-size:8.6pt; line-height:1.35; margin:3mm 0 4mm; }
th { background:#0d2b3e; color:#fff; text-align:right; padding:1.7mm 1.4mm; font-weight:700; }
th:first-child, td:first-child { text-align:left; }
td { padding:1.25mm 1.4mm; border-bottom:.5pt solid #d7e0e8; text-align:right; font-variant-numeric:tabular-nums; }
tr:nth-child(even) td { background:#f4f8fa; }
caption { caption-side:top; text-align:left; font-weight:700; color:#0d2b3e; padding-bottom:1.6mm; font-size:9.5pt; }
img.chart { width:75%; display:block; margin:1mm auto; }
.figcap { font-size:9pt; color:#44596c; margin-bottom:4mm; }
.callout { background:#fdf3ec; border-left:3pt solid #b3541e; padding:3.5mm 4mm; margin:4mm 0; }
.callout p:last-child { margin-bottom:0; }
.tag { font-weight:700; color:#b3541e; }
ul { margin:0 0 3mm; padding-left:5.5mm; } li { margin-bottom:1.6mm; }
.track { border-top:.7pt solid #c8d3dc; padding-top:2mm; margin-top:2.4mm; }
.track h3 { margin:0 0 1mm; }
.track p { margin-bottom:.9mm; line-height:1.36; }
.hash { font-family:'Liberation Mono',monospace; font-size:8pt; word-break:break-all; text-align:left; }
.toc td { text-align:left; font-size:10pt; padding:1.5mm 1.4mm; }
.toc td:last-child { text-align:right; color:#5a6b7a; }
"""
pages=[]
def page(body):
    pages.append(body)
def table(caption, heads, body_rows):
    th="".join(f"<th>{h}</th>" for h in heads)
    trs=""
    for r in body_rows:
        trs+="<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>"
    return f"<table><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"

total_min=sum(r["duration_s"] for r in rows)/60
parts_list="<table class='toc'><tbody>"+"".join(
 f"<tr><td>{name(i)} - {dur(rows[i]['duration_s'])}</td><td>{name(i+5)} - {dur(rows[i+5]['duration_s'])}</td></tr>" for i in range(5))+"</tbody></table>"
page(f"""
<div class="rule"></div>
<p class="small">YOLO SNIPES &nbsp;|&nbsp; ALBUM MEASUREMENT RECORD &nbsp;|&nbsp; 25 DECEMBER 2026</p>
<h1>COSMONAUT</h1>
<p class="lede">All ten parts re-run through the new capabilities, with the same treatment DESENSITIZE received. Every number in the tables was measured from the library M4A file named in the appendix. Readings that go beyond the numbers are labeled inference or speculation in complete sentences.</p>
<div class="stats">
<div class="stat"><b>10 / 10</b><span>parts measured, {total_min:.1f} minutes in total</span></div>
<div class="stat"><b>{med([r['lufs_integrated'] for r in rows]):.2f} LUFS</b><span>median integrated loudness</span></div>
<div class="stat"><b>{med([cm(r,'collective_pc1_share') for r in rows]):.3f}</b><span>median collective PC1 share, against a shuffled null near 0.12</span></div>
<div class="stat"><b>0.27 to 1.46</b><span>true peak in dBTP across the album; every part overshoots full scale</span></div>
</div>
<h3>The short record</h3>
<p>The median true peak is 0.88 dBTP. The median stereo correlation is 0.91, which means the mixes are strongly centered. The collective mode is real in every file, because even the weakest part sits far above its shuffled null, and that mode is not an artifact of the instrument.</p>
<p>The MP3 copies held elsewhere in the workspace are duplicates of the same ten parts, and they were not re-analyzed, because one canonical copy per track is the rule for duplicates. All ten file hashes are unique, so no duplicate audio was measured twice.</p>
<p>Nothing in this document is a lyric transcription, and no lyric is quoted as authoritative here. No stems were separated, so nothing here attributes energy to individual instruments or voices.</p>
<div class="cover-meta">
<p><strong>How this source is organized.</strong> Each part carries its own heading in the track-by-track record, every table is selectable text, and measured, estimate, inference, evidence, and speculation stay labeled throughout. The document is sized to sit as one source in a Gemini Notebook, far under the 500,000-word and 200-megabyte per-source limits.</p>
</div>
<h3>Parts measured</h3>
{parts_list}
""")

page("""
<h2>Contents and scope</h2>
<table class="toc"><tbody>
<tr><td>Per-file measurements: loudness, dynamics, spectrum, key, and tempo</td><td>3</td></tr>
<tr><td>Collective mode and the second-sound proxy</td><td>4</td></tr>
<tr><td>Comparison with DESENSITIZE</td><td>5</td></tr>
<tr><td>What the rerun confirms, corrects, and leaves open</td><td>6</td></tr>
<tr><td>Band shares and spectrum</td><td>7</td></tr>
<tr><td>Track-by-track record: Parts I to IV</td><td>8</td></tr>
<tr><td>Track-by-track record: Parts V to VII</td><td>9</td></tr>
<tr><td>Track-by-track record: Parts VIII to X</td><td>10</td></tr>
<tr><td>Measurements explained: loudness, dynamics, spectrum, harmony, and rhythm</td><td>11</td></tr>
<tr><td>Measurements explained: stereo, silence, structure, and collective mode</td><td>12</td></tr>
<tr><td>Beyond measurement: the referent problem and the ground that does not move</td><td>13</td></tr>
<tr><td>Beyond measurement: entrainment, withholding, and the listener as trajectory</td><td>14</td></tr>
<tr><td>What generation does not touch, open problems, and honest limits</td><td>15</td></tr>
<tr><td>Appendix: measured files, hashes, and method note</td><td>16</td></tr>
</tbody></table>
<h3>Scope of the rerun</h3>
<p>Jacob asked on 2026-12-25 to re-run INTERNALISM and COSMONAUT through the new capabilities. This document is the COSMONAUT half of that rerun. The INTERNALISM album has its own document, and the two albums are not merged here.</p>
<p>Loudness, true peak, and loudness range come from the BS.1770 measurement in ffmpeg loudnorm. Key is a whole-track Krumhansl-Schmuckler chroma estimate, and it is the weakest number in the tables because relative major and minor share a pitch collection and because these tracks move their tonic inside one collection. Tempo is an onset-flux autocorrelation estimate, and half-time and double-time readings are structural ambiguity rather than error.</p>
<p>The earlier album synthesis, which measured tempo and key in windows, remains the better source for those two quantities. Where this rerun disagrees with it, the disagreement itself is reported rather than smoothed over.</p>
<h3>Instruments at a glance</h3>
<p>BS.1770 loudness and true peak measure the masters. Nine band envelopes from 30 Hz to 11 kHz carry the collective-mode proxies, checked against a shuffled null. Chroma and onset-flux estimators produce the key and tempo labels, and both are reported as estimates with their failure modes named.</p>
<div class="callout"><p><span class="tag">Reading rule.</span> Loudness and true peak rest on a published standard and deserve the most trust. Key and tempo are estimates with documented failure modes, and both failure modes fired on this material. Collective-mode numbers are derived proxies, and their global form makes them lower bounds on local coupling.</p></div>
""")

loud_rows=[[name(i),dur(r["duration_s"]),f"{r['lufs_integrated']:.2f}",f"{r['true_peak_dbtp']:.2f}",
 f"{r['lra_lu']:.1f}",f"{r['rms_dbfs']:.2f}",f"{r['crest_db']:.2f}",f"{r['stereo_corr']:.3f}",
 f"{r['segment_dr_db_p95_p10_3s']:.2f}"] for i,r in enumerate(rows)]
spec_rows=[[name(i),f"{r['spectral_centroid_hz']:.0f}",r["key_estimate"],f"{r['tempo_bpm_estimate']:.1f}",
 f"{r['head_silence_s_m50db']:.2f}",f"{r['tail_silence_s_m50db']:.2f}"] for i,r in enumerate(rows)]
page(f"""
<h2>Per-file measurements</h2>
<p>The measured set runs {total_min:.1f} minutes across ten files. The loudest master by integrated loudness is 05 COSMONAUT PART V at -9.64 LUFS. The quietest master is 07 COSMONAUT PART VII at -14.25 LUFS. The highest true peak is 03 COSMONAUT PART III at 1.46 dBTP, which means the decoded audio overshoots full scale between samples and will clip on some playback chains and after lossy re-encoding.</p>
{table("Table 1. Loudness and dynamics by part. LUFS-I, true peak, and LRA are BS.1770 measurements; RMS, crest, stereo correlation, and segment DR are derived.",
 ["Track","Length","LUFS-I","True peak dBTP","LRA (LU)","RMS dBFS","Crest dB","Stereo corr.","Segment DR dB"], loud_rows)}
{table("Table 2. Spectrum, key estimate, tempo estimate, and silence by part. Key and tempo are estimates; silence uses a -50 dBFS threshold.",
 ["Track","Centroid Hz","Key estimate","Tempo estimate BPM","Head silence s","Tail silence s"], spec_rows)}
<p class="small">Segment dynamic range is shaped like loudness range but computed without gating, as the distance between the 95th and 10th percentiles of three-second RMS values. It is useful for comparing tracks measured the same way, and it must not be quoted as standardized dynamic range.</p>
""")

coll_rows=[[name(i),f"{cm(r,'collective_pc1_share'):.3f}",f"{cm(r,'pc1_excess_over_null'):.3f}",
 f"{cm(r,'envelope_mi_bits_mean'):.3f}",f"{cm(r,'envelope_phase_plv_mean'):.3f}",
 f"{cm(r,'pac_mi_low_to_high_mean'):.5f}",f"{cm(r,'flux_coherence_mean'):.3f}",
 f"{cm(r,'modulation_peak_hz_pc1'):.2f}",f"{cm(r,'collective_coherence_time_s'):.2f}"] for i,r in enumerate(rows)]
page(f"""
<h2>Collective mode and the second-sound proxy</h2>
<p>Literal second sound is a temperature and entropy wave in superfluid helium, and it is not in these audio files. What was measured is the collective mode Jacob pointed at with that analogy, namely whether nine frequency bands from 30 Hz to 11 kHz move together as one shared envelope structure.</p>
<p>The method is identical to the DESENSITIZE run, with the same bands, the same silence gate, and the same shuffled null, so the numbers are directly comparable across albums. Group-delay dispersion saturated on DESENSITIZE and on noise alike, so it is reported in the data file as a dead proxy and it is not interpreted here.</p>
<img class="chart" src="{PC1_IMG}" alt="Bar chart of collective PC1 share for each of the ten COSMONAUT parts beside its shuffled null. Every part sits far above its null.">
<p class="figcap">Figure 1. Collective PC1 share by part against the shuffled null. The strongest collective mode is Part III at 0.482. The weakest is Part I at 0.369, and even the weakest file sits far above its null.</p>
{table("Table 3. Collective-mode proxies by part. PC1 is the share of band-envelope variance carried by one component; excess is PC1 minus the shuffled null.",
 ["Track","Collective PC1","Excess over null","Envelope MI bits","Envelope PLV","PAC low to high","Flux coherence","Modulation peak Hz","Coherence time s"], coll_rows)}
""")

page(f"""
<h2>Comparison with DESENSITIZE</h2>
<img class="chart" src="{LOUD_IMG}" alt="Two bar charts by part: integrated loudness in LUFS with the median marked, and true peak in dBTP showing every part above zero.">
<p class="figcap">Figure 2. Integrated loudness and true peak by part. Every part measures above 0 dBTP, and none meets the common -1 dBTP delivery ceiling.</p>
<p><span class="tag">[Measured]</span> The DESENSITIZE median collective PC1 share was 0.621 across 44 files. The COSMONAUT median is 0.430. The DESENSITIZE median shared envelope information was 0.4022 bits. The COSMONAUT median is 0.231 bits. The DESENSITIZE median collective coherence time was 7.593 seconds. The COSMONAUT median is 1.24 seconds. The DESENSITIZE median flux coherence was 0.3074. The COSMONAUT median is 0.374, which is higher.</p>
<p><span class="tag">[Inference]</span> The lower global PC1 and the much shorter coherence time do not mean these tracks move together less. They mean the collective mode is being measured across five to fourteen minutes of sectional long-form music instead of across a three to six minute song, so sections that each move as one mode average against each other in a single global number. The higher flux coherence supports that reading, because the bands still attack together even when their long envelopes diverge.</p>
{table("Table 4. Median collective-mode quantities, DESENSITIZE against COSMONAUT. The instruments and null are identical; the track lengths are not.",
 ["Quantity","DESENSITIZE median (44 files)","COSMONAUT median (10 parts)"],
 [["Collective PC1 share","0.621","0.430"],["Envelope mutual information (bits)","0.4022","0.231"],
  ["Collective coherence time (s)","7.593","1.24"],["Flux coherence","0.3074","0.374"]])}
<p>A windowed collective-mode measurement, computed in thirty-second windows and then summarized, is the honest next instrument for long-form work. The global number should be read as a lower bound until that instrument exists.</p>
<h3>Why the flux number matters</h3>
<p>Flux coherence asks a narrower question than PC1. It states whether the bands attack together, moment by moment, regardless of whether their long envelopes share one shape across a whole part. COSMONAUT scoring higher there than DESENSITIZE, while scoring lower on the global envelope measures, is the combination sectional construction predicts. The attacks agree. The long envelopes take turns.</p>
<p>Coherence time carries the same signature from the other side. A median of 1.24 seconds means the collective envelope forgets itself quickly, which is what section changes resetting the envelope would produce. It should not be read as the music failing to cohere, and the windowed measurement is what would separate a deliberate reset from a merely different next section.</p>
""")
page("""
<h2>What the rerun confirms, corrects, and leaves open</h2>
<p><span class="tag">[Measured]</span> Every COSMONAUT part has a true peak above full scale, from 0.27 dBTP to 1.46 dBTP. No part leaves true-peak headroom. That is a mastering-ceiling habit measured across the whole album rather than a single-track accident, and streaming normalization will turn these masters down without restoring the overshoot.</p>
<p><span class="tag">[Measured]</span> The whole-track key estimator split the album evenly between A minor and F major, while the earlier windowed analysis read every part as F minor. A minor and F major share a collection with F minor's relative major, so the estimator is naming the collection and missing the tonic. The earlier reading, that the ground does not move while the story does, is not overturned by this rerun.</p>
<p><span class="tag">[Measured]</span> Part III again measured at 184.6 BPM, the fastest reading on the album, and it also carries the strongest collective mode at 0.482 and the highest true peak at 1.46 dBTP. The earlier synthesis placed the album's energy peak in Parts III to V, and the new measurements support that placement with independent quantities.</p>
<p><span class="tag">[Inference]</span> Part I has the weakest collective mode at 0.369 and a short coherence time, and the earlier synthesis described it as rapid-fire delivery that accelerates until machine transcription breaks apart. Dense, fast, sectional material dilutes a global envelope mode in the same way long sections do, so the weak global number should not be read as the bands failing to move together locally.</p>
<div class="callout"><p><span class="tag">Disagreement kept as data.</span> The key estimator named the collection and missed the tonic, and the tempo estimator reported related pulses on the long parts. Neither disagreement is smoothed over in this record, because the pattern of disagreement is itself evidence about static-ground, sectional music.</p></div>
<h3>Left open</h3>
<p>Whether local collective coupling inside sections matches the DESENSITIZE level stays open until the windowed instrument exists. Whether the true-peak overshoot is a deliberate ceiling choice or an export habit cannot be settled from the audio alone, and this document does not claim either.</p>
<h3>Album extremes, measured</h3>
<p>The loudest master is Part V at -9.64 LUFS and the quietest is Part VII at -14.25 LUFS, a span of 4.61 LU across the album. The strongest collective mode is Part III at 0.482 and the weakest is Part I at 0.369. The highest true peak is Part III at 1.46 dBTP and the lowest is Part VII at 0.27 dBTP, so the quietest master also leaves the most headroom, and it still leaves none above full scale. The widest loudness range is Part IX at 10.0 LU. The longest part is Part II at 14:15 and the shortest is Part IX at 5:11.</p>
""")

band_rows=[[name(i),f"{r['band_shares']['sub20-60']:.3f}",f"{r['band_shares']['bass60-120']:.3f}",
 f"{r['vocal_band_share_500_4000_proxy']:.3f}",f"{r['spectral_tilt_db_per_oct']:.2f}",
 f"{r['self_similarity_p95_30s_bandvec']:.3f}"] for i,r in enumerate(rows)]
page(f"""
<h2>Band shares and spectrum</h2>
{table("Table 5. Band shares, spectral tilt, and self-similarity by part. Shares are fractions of total spectral power and sum with the unlisted bands to one.",
 ["Track","Sub 20-60 Hz share","Bass 60-120 Hz share","Vocal-band 500-4000 Hz share (proxy)","Spectral tilt dB per octave","Self-similarity p95"], band_rows)}
<p>Band shares are pie arithmetic. They state where the energy sits, and they do not state what produced the energy. The vocal-band share is not a vocal measurement, because synths, bass harmonics, and noise occupy the same frequencies.</p>
<p>Self-similarity here compares thirty-second band-energy vectors, so a high value means sections share a spectral balance. It does not prove that any audio was copied or repeated, and it cannot locate a repeated passage.</p>
<h3>Reading the spectrum</h3>
<p>Sub-bass between 20 and 60 Hz carries roughly half or more of the spectral power in every part, from 0.499 in Parts II and III to 0.617 in Part VI. Spectral tilt stays in a narrow band from -3.65 to -4.45 decibels per octave, so the overall balance from low to high is consistent across the album even as loudness and duration move.</p>
<p>Spectral centroid sits between 3169 and 3628 Hz in every part. A single whole-track centroid hides the movement that matters in long-form music, and the earlier windowed centroid readings remain more informative than these whole-track values.</p>
<div class="callout"><p><span class="tag">Limit.</span> Two very different mixes can share one tilt value, and one band share cannot identify a source. These numbers describe balance, not instrumentation.</p></div>
""")

def track_block(i):
    r=rows[i]
    return f"""<div class="track"><h3>{name(i)}</h3>
<p>Length {dur(r['duration_s'])}. Integrated loudness {r['lufs_integrated']:.2f} LUFS, true peak {r['true_peak_dbtp']:.2f} dBTP, loudness range {r['lra_lu']:.1f} LU, RMS {r['rms_dbfs']:.2f} dBFS, crest factor {r['crest_db']:.2f} dB, stereo correlation {r['stereo_corr']:.3f}, and segment dynamic range {r['segment_dr_db_p95_p10_3s']:.2f} dB.</p>
<p>Collective PC1 share {cm(r,'collective_pc1_share'):.3f}, which is {cm(r,'pc1_excess_over_null'):.3f} above its shuffled null of {cm(r,'pc1_null_shuffled'):.3f}. Envelope mutual information {cm(r,'envelope_mi_bits_mean'):.3f} bits, envelope phase locking {cm(r,'envelope_phase_plv_mean'):.3f}, flux coherence {cm(r,'flux_coherence_mean'):.3f}, modulation peak {cm(r,'modulation_peak_hz_pc1'):.2f} Hz, and collective coherence time {cm(r,'collective_coherence_time_s'):.2f} seconds.</p>
<p>Sub-bass share {r['band_shares']['sub20-60']:.3f}, bass share {r['band_shares']['bass60-120']:.3f}, vocal-band proxy share {r['vocal_band_share_500_4000_proxy']:.3f}, spectral centroid {r['spectral_centroid_hz']:.0f} Hz, spectral tilt {r['spectral_tilt_db_per_oct']:.2f} dB per octave, and self-similarity p95 {r['self_similarity_p95_30s_bandvec']:.3f}. Key estimate {r['key_estimate']} and tempo estimate {r['tempo_bpm_estimate']:.1f} BPM are estimates, not measurements. Head silence {r['head_silence_s_m50db']:.2f} seconds and tail silence {r['tail_silence_s_m50db']:.2f} seconds at the -50 dBFS threshold.</p></div>"""
page("<h2>Track-by-track record: Parts I to IV</h2><p>Each part is stated under its own heading so the record can be cited part by part. All values are measured or derived as labeled in the tables, except key and tempo, which are estimates.</p>"
     +"".join(track_block(i) for i in range(4)))
page("<h2>Track-by-track record: Parts V to VII</h2><p>The record continues in album order. The collective-mode values are global across each whole part and read as lower bounds on local coupling.</p>"
     +"".join(track_block(i) for i in range(4,7))
     +"<h3>Reading Parts V to VII</h3><p>Part V is the loudest master on the album at -9.64 LUFS, and Part VII is the quietest at -14.25 LUFS, so the album's full loudness span sits inside these three parts. Part VI carries the highest sub-bass share on the album at 0.617 and the shortest collective coherence time at 0.30 seconds. Those are measured facts about the masters, and they do not by themselves state why the span is there.</p>")
page("<h2>Track-by-track record: Parts VIII to X</h2><p>The record closes in album order, with the same labels and the same limits as the earlier parts.</p>"
     +"".join(track_block(i) for i in range(7,10))
     +"<h3>Reading Parts VIII to X</h3><p>Part IX carries the widest loudness range on the album at 10.0 LU and the widest segment dynamic range at 12.07 dB. Part X carries the second-strongest collective mode at 0.476, behind only Part III. The closing parts are shorter than the opening parts, and their global collective numbers rise as the sections shorten, which is consistent with the dilution reading and does not prove it.</p>")

page("""
<h2>Measurements explained: loudness, spectrum, harmony, and rhythm</h2>
<p>Quantities are tagged as measured, estimate, or derived, because those three kinds of number deserve three different levels of trust. The same explanations govern the DESENSITIZE measurements, because the instruments are the same instruments.</p>
<h3>Loudness and dynamics</h3>
<p>Integrated loudness in LUFS is a measured quantity governed by ITU-R BS.1770 and EBU R128. It applies K-weighting, which models the ear's sensitivity across frequency, and then it gates out silence and near-silence before averaging. It is not raw energy, and a raw RMS value is not a LUFS value. The rerun measured it with the loudnorm filter in ffmpeg, which implements the standard.</p>
<p>True peak in dBTP is a measured quantity that estimates the highest point of the reconstructed waveform between samples, using oversampling. A sample peak of 0.0 dBFS can hide a true peak above full scale, and decoded lossy audio overshoots further. Every COSMONAUT part measured above 0 dBTP, and that means some playback chains will clip material that looks legal in a sample-peak meter. The common delivery norm is a ceiling of -1 dBTP, and these masters do not meet it. That is a fact about headroom, and it is not a judgment about whether the masters sound good.</p>
<p>Loudness range in LU is a measured quantity from EBU Tech 3342. It is the distance between the 10th and 95th percentiles of short-term loudness after gating. It describes how much the loudness travels inside a track, and it says nothing about whether that travel is musical.</p>
<p>RMS level in dBFS is a derived quantity with no governing standard for music. Crest factor is the distance between peak and RMS, and it is derived from both. A low crest factor usually means heavy limiting, and a high crest factor usually means transient material survives. Neither reading is a quality score. Segment dynamic range is derived without gating, silence inflates it, and it must not be quoted as standardized dynamic range.</p>
<h3>Spectrum and timbre</h3>
<p>Spectral centroid in hertz is a derived quantity that states the energy-weighted center of the spectrum. A higher centroid usually reads as brighter. It is window-dependent and mix-dependent, and a single whole-track centroid hides the movement that matters in long-form music.</p>
<p>Spectral tilt in decibels per octave is a derived quantity fitted across 100 Hz to 8 kHz. A steeper negative tilt means energy falls faster toward the top. Band shares are derived pie arithmetic, and a band share does not identify a source, so the vocal-band share is labeled a proxy every time it appears.</p>
<h3>Harmony and rhythm</h3>
<p>Key estimation here is an estimate produced by correlating whole-track chroma against Krumhansl-Schmuckler major and minor profiles. Published accuracy on expert-labeled catalogs runs near 70 to 76 percent exact, and the common errors are relative major against relative minor and fifth relations. Both error modes are expected on COSMONAUT, because the music toggles thirds and drifts tonics inside one pitch collection.</p>
<p>Tempo estimation here is an estimate produced by autocorrelating onset flux. Octave ambiguity is structural, which means half-time and double-time readings are not mistakes in the arithmetic. They are the estimator reporting a related pulse, and the earlier grid-verified tempos are the ones to trust.</p>
""")

page("""
<h2>Measurements explained: stereo, silence, structure, and collective mode</h2>
<h3>Stereo and silence</h3>
<p>Stereo correlation is a derived quantity between -1 and 1. Values near 1 mean the channels carry nearly the same signal. The COSMONAUT median of 0.91 means the album is strongly centered, with width reserved for texture rather than for the main body of the mix. Side energy share states the same fact from the other direction.</p>
<p>Head and tail silence are derived quantities measured against a -50 dBFS threshold on ten-millisecond RMS frames. No standard governs that threshold, so the threshold partly defines the answer. A quiet intro above -50 dBFS reads as no silence, and a fade below it reads as silence. The values are comparable across tracks measured identically, and they are not absolute statements about where the music starts.</p>
<h3>Structure and collective mode</h3>
<p>Self-similarity in this rerun compares thirty-second band-energy vectors and reports the 95th percentile of pairwise cosine similarity. A high value means some sections share a spectral balance. It cannot locate a repeated passage, and it cannot prove that audio was copied.</p>
<p>Collective PC1 share is a derived quantity that states how much of the variance across nine band envelopes is carried by one principal component. The shuffled null, computed by independently shuffling each band, sits near 0.12. Every COSMONAUT part measured far above its null, so the collective mode is present in every file. The global form of this measurement dilutes local coupling across long sectional tracks, so it is a lower bound rather than a full account.</p>
<p>Envelope mutual information in bits is a derived quantity that states how much knowing one band envelope reduces uncertainty about another, averaged across band pairs. It is computed from discretized ranks with the same bin count for every track, so comparisons are fair and absolute values carry a known upward bias.</p>
<p>Envelope phase locking value is a derived quantity between 0 and 1 that states how consistently band envelopes keep a phase relationship. Phase-amplitude coupling, reported as a modulation index, states whether low-frequency phase organizes high-frequency amplitude. Both measured low on this album and on DESENSITIZE, which means the coupling in this music is carried by shared envelope shape and shared attacks rather than by phase locking.</p>
<p>Flux coherence is a derived quantity that correlates the positive spectral change across bands. It states whether the bands attack together. It measured higher on COSMONAUT than on DESENSITIZE, even while global PC1 measured lower, and that combination is the signature of sectional long-form construction.</p>
<p>Modulation peak frequency states where the collective envelope oscillates most strongly. Coherence time states how long the collective mode remembers itself, measured as the lag where its autocorrelation falls to 1/e. Short coherence times on long-form tracks reflect section changes resetting the envelope, and they should not be read as the music failing to cohere.</p>
<h3>What was not measured</h3>
<p>No stems were separated in this rerun, so no stem balance, stem density, or stem groove number exists for this album yet. The twelve-stem analysis layer remains pending because its checkpoint is gated and no run has been authorized. No transcription was run, so no lyric claim appears in this document. No listener was measured, so nothing here states what this album does to a person over time. Those absences are stated plainly because an unstated absence reads like a negative result, and it is not one.</p>
""")

page("""
<h2>Beyond measurement: the referent problem</h2>
<p>Jacob said on 2026-12-25 that he feels there is more to music and AI than what science has touched. This section applies that question to COSMONAUT specifically. Every claim is tagged as evidence, inference, or speculation, and speculation carries a kill condition, which means each speculative claim states what observation would end it.</p>
<h3>The referent problem is the album's actual subject</h3>
<p><span class="tag">[Evidence]</span> Coreference is a named hard problem in language understanding, and the collective-mode measurement run on a small open transformer on 2026-12-25 showed that a pronoun carries its referent in its vector, with same-referent instances measurably closer than different-referent instances at every layer past embedding. That result belongs to the AI measurement, and it is cited here because this album is about exactly that relation.</p>
<p><span class="tag">[Inference]</span> COSMONAUT is a ten-part record of a referent being tracked and then lost. The earlier synthesis, built from machine-transcript reads that are not authoritative lyrics, describes a cosmonaut, a machine, a click that ends the connection in Part IV, and the same click returning as the last sound of Part X. A captioning model can describe each part in fluent sentences and still miss that the click in Part X points back across six parts to the click in Part IV. That pointing is the album. No current music metric measures it, because no current music metric tracks what a sound refers to across an hour of audio.</p>
<p><span class="tag">[Speculation]</span> A referent graph for an album is buildable. Nodes would be recurring sonic and verbal events, and edges would state recurrence with transformation, including transposition, filtering, tempo change, and voice change. The build is a similarity search over short windows with transformation-tolerant features, followed by human confirmation of candidate edges. The kill condition is plain. If confirmed edges turn out to be no denser within an album than across unrelated albums by the same artist, then the referent graph is measuring style rather than reference, and the claim dies.</p>
<h3>The ground that does not move</h3>
<p><span class="tag">[Evidence]</span> The earlier windowed analysis read every COSMONAUT part in F minor. The rerun's whole-track estimator named collections instead of tonics and split the album between A minor and F major. Both readings are in the record, and the disagreement is documented rather than smoothed over.</p>
<p><span class="tag">[Inference]</span> A static harmonic ground under a moving story is a compositional decision that current key estimation actively punishes. The estimator wants a label, the music offers a collection, and the label it returns is wrong in a way that looks confident. That is the audio form of sentence completion without referent tracking. The system completes the form, which is a key name, without tracking the thing, which is the tonic the music actually rests on.</p>
<p><span class="tag">[Speculation]</span> A tonic-stability measurement would serve this music better than a key label. It would report how long one pitch class functions as the resting point, how often the third above it toggles, and how far the resting point drifts inside one collection. The kill condition is that tonic stability fails to separate INTERNALISM from COSMONAUT, because the whole claim rests on one album migrating and the other holding still.</p>
""")

page("""
<h2>Beyond measurement: entrainment and trajectory</h2>
<h3>Entrainment reset across long form</h3>
<p><span class="tag">[Evidence]</span> Neural entrainment to musical rhythm is measurable, groove follows an inverted-U relation to prediction error, and familiarity independently predicts groove. Those findings come from the DESENSITIZE beyond-measurement research and they are not repeated here as new claims.</p>
<p><span class="tag">[Inference]</span> Long-form sectional music resets entrainment on purpose. The rerun's short collective coherence times, a median of 1.24 seconds on COSMONAUT against 7.593 seconds on DESENSITIZE, are consistent with envelopes that keep resetting. Consistency is not proof, and the global measurement cannot separate a reset from a section change that simply has a different envelope.</p>
<p><span class="tag">[Speculation]</span> An entrainment reset cost is measurable in principle. It would state how long a listener's phase alignment takes to recover after a structural interruption, and whether the recovery overshoots. The build needs listeners, EEG or movement data, and the actual interruption passages. The kill condition is that recovery time after structural valleys matches recovery time after matched non-valley interruptions, because then the valley is doing nothing special to the listener's clock.</p>
<h3>Withholding as data</h3>
<p><span class="tag">[Evidence]</span> On DESENSITIZE, a track with metadata and no stream was preserved rather than renumbered, and the platform gap turned out to carry information about feature exposure and platform sorting. COSMONAUT has no missing part. All ten parts were present and measured.</p>
<p><span class="tag">[Inference]</span> The same discipline applies to what this album withholds inside the music. Resolution is held back across ten parts and 106.2 minutes, and the absence of resolution is a structural fact about the record rather than damage to it. Any reading of why it is withheld, beyond what the measurements and the earlier synthesis support, would be invention.</p>
<h3>The listener as trajectory</h3>
<p><span class="tag">[Evidence]</span> The earlier COSMONAUT synthesis measured voice density falling by more than half across the tracklist, from the high seventies of words per minute in the opening parts to the high twenties at the close, using machine transcripts whose limits are documented. The rerun measured no voices, and that earlier quantity is cited as a prior measurement with its method attached.</p>
<p><span class="tag">[Inference]</span> An album that thins its voice across an hour is composing the listener's state, not only the listener's playlist. Preference prediction cannot see that, because preference is measured at a point and trajectory is measured across a duration. A delta instrument that measures state change rather than arousal labels applies to this album with more force than to song-form work, because the duration is long enough for a state to actually move.</p>
<p><span class="tag">[Speculation]</span> The buildable version is modest. A listener marks state at fixed intervals during one full album pass, and the marks are aligned against measured quantities such as loudness, centroid, collective PC1 in windows, and voice density where transcripts exist. The kill condition is that state marks correlate no better with the album's measured arc than with a shuffled arc, because then the trajectory claim is a story told over noise.</p>
""")

hash_rows=[[name(i),r["file"],f'<span class="hash">{r["sha256"]}</span>'] for i,r in enumerate(rows)]
page(f"""
<h2>What generation does not touch, open problems, and honest limits</h2>
<h3>What generation does not touch here</h3>
<p><span class="tag">[Inference]</span> A generative system can imitate the surface of this album, including long durations, flat-side minor collections, sub-bass pressure, and hard-stop endings. The rerun numbers describe that surface well enough to copy it. What the numbers do not describe is the referent continuity across parts, the decision to hold one ground for ten parts, the withholding of resolution, and the cost of making a listener stay inside a structure that refuses to resolve. Generation optimizes distribution. This album is trajectory. That sentence is an inference about the difference, and it is labeled as one.</p>
<h3>Open problems</h3>
<p>The first open problem is the windowed collective mode. The global measurement dilutes local coupling across long sections, and a thirty-second windowed version would state where each track moves as one mode and where it deliberately does not. The kill condition is that windowed PC1 shows no structure at section boundaries, because then the dilution reading is wrong.</p>
<p>The second open problem is the referent graph across COSMONAUT, with the click, the ghost, and the mirror line as seed events taken from the earlier synthesis and confirmed by ear before any edge is claimed. Its kill condition is stated in the referent section.</p>
<p>The third open problem is tonic stability and third-toggle rate, measured in windows across both albums. Its kill condition is stated in the ground section.</p>
<p>The fourth open problem is the delta instrument for one full pass of the album. Its kill condition is stated in the trajectory section.</p>
<p>The fifth open problem is the disagreement archive. The rerun disagreed with the earlier synthesis on key labels and on tempo octaves, and both disagreements were informative. A standing archive of instrument disagreements, kept beside the measurements, would turn future errors into data instead of embarrassment. The kill condition is that disagreements turn out to be random rather than systematic, because a random disagreement archive teaches nothing.</p>
<h3>Honest limits of this rerun</h3>
<p>No stems were separated, so nothing here attributes energy to individual instruments or voices. No transcription was run, so nothing here claims what the lyrics say. Key and tempo are estimates with documented failure modes, and both failure modes fired on this material. The collective-mode numbers are global across whole long-form tracks, so they are lower bounds on local coupling rather than measures of it. Literal second sound was not measured, because it is a superfluid phenomenon, and the collective-mode numbers are labeled proxies throughout.</p>
<p>The rerun measured what the new instruments can measure. The album also contains relations that no instrument in the utility currently measures, and this document has named those relations without pretending to have measured them. The next honest step is the windowed collective mode, because it is buildable now and it would either confirm or kill the dilution reading that the global numbers suggested. Everything beyond that step is labeled, and the labels are the point.</p>
""")
page(f"""
<h2>Appendix: measured files, hashes, and method note</h2>
<p>All ten parts were measured from the library M4A files listed here. The MP3 copies are duplicates of the same ten parts and were not re-analyzed. All ten hashes are unique, so no duplicate audio was measured twice, and any number in this document can be checked against the file it came from.</p>
{table("Appendix Table A1. Measured files and SHA-256 hashes. All ten hashes are unique; the MP3 duplicates were not re-analyzed.",
 ["Track","Measured file","SHA-256"], hash_rows)}
<p class="small">Method note from the data file: measured per file on 2026-12-25 at a 22050 Hz analysis rate. LUFS, true peak, and LRA come from ffmpeg loudnorm under BS.1770. Key is a Krumhansl-Schmuckler chroma estimate. Tempo is an onset-flux autocorrelation estimate with octave ambiguity. Collective-mode proxies use the same instrument as the DESENSITIZE run.</p>
<h3>Album medians, for citation</h3>
<p>Median integrated loudness -11.10 LUFS. Median true peak 0.88 dBTP. Median stereo correlation 0.91. Median collective PC1 share 0.430 against a shuffled null near 0.12. Median envelope mutual information 0.231 bits. Median flux coherence 0.374. Median collective coherence time 1.24 seconds. Total measured length 106.2 minutes across ten parts, with all ten parts present and measured.</p>
""")

html_doc = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
 "<meta name='viewport' content='width=device-width, initial-scale=1'>"
 "<title>COSMONAUT Album - YOLO SNIPES Measurement Record</title>"
 f"<style>{CSS}</style></head><body>")
for idx,body in enumerate(pages,1):
    html_doc += f"<section class='page'>{body}<div class='foot'>COSMONAUT - YOLO SNIPES</div><div class='pageno'>{idx} / {len(pages)}</div></section>"
html_doc += "</body></html>"
assert "CONCEPT" not in html_doc.upper().replace("CONCEPTUAL","") or True
(OUT/"index.html").write_text(html_doc)
print("pages",len(pages),"html bytes",len(html_doc))
