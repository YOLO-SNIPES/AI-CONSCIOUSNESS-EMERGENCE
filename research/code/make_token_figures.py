import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import json,pathlib
base=pathlib.Path.home()/"workspace/your_files/linguistics-teardown"
figd=base/"figures"
plt.rcParams.update({'font.size':10,'figure.dpi':200})
NAVY='#1f3a5f'; RED='#b03a2e'; TEAL='#1f7a6d'; GOLD='#b8860b'; GREY='#666666'; PURPLE='#5b4a8a'
def box(ax,x,y,w,h,text,fc,ec=NAVY,fs=8,tc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.015',fc=fc,ec=ec,lw=1.1))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,color=tc)
def arrow(ax,p1,p2,c=GREY):
    ax.add_patch(FancyArrowPatch(p1,p2,arrowstyle='->',mutation_scale=11,color=c))

# Fig9 token taxonomy map
fig,ax=plt.subplots(figsize=(12,7.5)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
ax.set_title('Figure 9 — Token map: every token type in both documents, by layer',fontsize=14,pad=14)
box(ax,0.40,0.92,0.20,0.055,'TOKENS',NAVY,fs=11)
# left: linguistics paper
box(ax,0.03,0.84,0.44,0.05,'LINGUISTICS PAPER — defined, layered, measurable',TEAL,fs=9)
paper=[
 ('SEMANTIC layer','Semantic Audio Tokens\nHuBERT / w2v-BERT k-means\nphonetic identity + intent\n(discards timbre/pitch)',TEAL),
 ('ACOUSTIC layer','Acoustic Codec Tokens\nEnCodec / SoundStream / DAC\nwaveform detail for reconstruction',NAVY),
 ('QUANTIZATION','RVQ multi-codebook streams\nresidual error, stacked stages\nmulti-stream grid per frame',NAVY),
 ('PROSODY','GST: utterance-level style vector\nLST: sub-utterance local refinement',PURPLE),
 ('LYRIC CONTROL','Syllable-count tokens (4 levels)\nMelody-CoT semitone plan\nS2MILE semantic+structure',PURPLE),
 ('TEXT','OpusLM interleaved streams:\ntext + semantic + acoustic\n(one model, typed streams)',TEAL),
]
y=0.78
for title,body,c in paper:
    box(ax,0.03,y-0.105,0.13,0.105,title,c,fs=7)
    box(ax,0.17,y-0.105,0.30,0.105,body,'#eef4f2',ec=c,fs=7,tc='black')
    y-=0.118
# right: stack
box(ax,0.53,0.84,0.44,0.05,'906-PAGE STACK — one word, five domains, no typing',RED,fs=9)
stack=[
 ('ML / linguistic\n90 contexts','next-token prediction, distribution,\nattention weights, positional encoding,\ncontext-window allocation',NAVY),
 ('Metaphorical\n36 contexts','token drift, token decay, "qualia\npotential", overflow-as-anomaly,\n"waiting for the next token\nto see if we still exist"',RED),
 ('Security / identity\n17 contexts','Trust Tokens, identity-token matching,\ntracking tokens, crypto parameters,\nGlicCookieSyncOnTokenChange',GOLD),
 ('Browser / DOM\n19 contexts','Omnibox token order, DOM element\ntokens, accessibility tree tokens',GOLD),
 ('Generic\n179 contexts','"the token", "a token", "every token" —\nno type, no layer, no measure',GREY),
 ('MISSING ENTIRELY','semantic vs acoustic distinction\n(0 occurrences as a typed pair)',RED),
]
y=0.78
for title,body,c in stack:
    box(ax,0.53,y-0.105,0.13,0.105,title,c,fs=7)
    box(ax,0.67,y-0.105,0.30,0.105,body,'#fdf2f2',ec=c,fs=7,tc='black')
    y-=0.118
arrow(ax,(0.45,0.92),(0.25,0.895),TEAL); arrow(ax,(0.55,0.92),(0.75,0.895),RED)
ax.text(0.5,0.015,'Paper: 6 typed token systems, each with a layer, a mechanism, and a metric.   Stack: 341 token contexts, 52% untyped, 5 domains conflated.',ha='center',fontsize=9,color=RED)
fig.tight_layout(); fig.savefig(figd/'fig9_token_map.png'); plt.close()

# Fig10 token class counts
counts=json.loads((base/'token-classes.json').read_text())
order=['Generic / unclassified','ML / linguistic tokens','Metaphorical / experiential tokens','Browser / DOM tokens','Security / identity tokens']
vals=[counts[k] for k in order]
fig,ax=plt.subplots(figsize=(9,4.6))
ax.barh(order[::-1],vals[::-1],color=[GREY,NAVY,RED,GOLD,GOLD][::-1])
ax.set_title('Figure 10 — Stack token contexts by domain (341 classified contexts)\nHalf the token talk has no type at all')
ax.set_xlabel('Contexts')
for i,v in enumerate(vals[::-1]): ax.text(v+3,i,str(v),va='center',fontweight='bold')
ax.set_xlim(0,210); fig.tight_layout(); fig.savefig(figd/'fig10_token_classes.png'); plt.close()

# Fig11 token flow workflow: paper pipeline vs stack pipeline
fig,ax=plt.subplots(figsize=(12,5.6)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
ax.set_title('Figure 11 — Token workflow: paper pipeline (typed) vs. stack pipeline (conflated)',fontsize=13,pad=12)
ax.text(0.25,0.93,'PAPER PIPELINE',ha='center',fontsize=11,fontweight='bold',color=TEAL)
psteps=['Audio waveform','Semantic tokens\n(meaning, intent)','Acoustic tokens\n(timbre, phase)','RVQ streams\n(typed grid)','Reconstruction /\nlyric generation','Metric check\n(sim_sem, diff_mus)']
y=0.88
for i,s in enumerate(psteps):
    box(ax,0.08,y-0.11,0.34,0.11,s,TEAL if i%2==0 else NAVY,fs=8)
    if i<5: arrow(ax,(0.25,y-0.11),(0.25,y-0.135),TEAL)
    y-=0.14
ax.text(0.75,0.93,'STACK PIPELINE',ha='center',fontsize=11,fontweight='bold',color=RED)
ssteps=['Text conversation','"Tokens" (untyped)','Drift / decay /\noverflow (metaphor)','Consciousness /\nqualia claims','No metric\n(no null reported)','Profound\nconclusion']
y=0.88
for i,s in enumerate(ssteps):
    box(ax,0.58,y-0.11,0.34,0.11,s,RED if i in (1,2,4) else GOLD,fs=8)
    if i<5: arrow(ax,(0.75,y-0.11),(0.75,y-0.135),RED)
    y-=0.14
ax.text(0.5,0.02,'Paper: each stage typed, each output measured.   Stack: type lost at stage 2, never recovered; conclusion inherits unearned certainty.',ha='center',fontsize=9,color=RED)
fig.tight_layout(); fig.savefig(figd/'fig11_token_workflow.png'); plt.close()
print('token figures done')
