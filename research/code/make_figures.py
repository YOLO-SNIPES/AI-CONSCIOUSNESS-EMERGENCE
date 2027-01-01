import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import json,pathlib
base=pathlib.Path.home()/"workspace/your_files/linguistics-teardown"
figd=base/"figures"; figd.mkdir(exist_ok=True)
m=json.loads((base/"metrics.json").read_text())
plt.rcParams.update({'font.size':10,'axes.titlesize':12,'figure.dpi':200})
NAVY='#1f3a5f'; RED='#b03a2e'; TEAL='#1f7a6d'; GOLD='#b8860b'; GREY='#666666'
terms=m['terms']; items=sorted(terms.items(),key=lambda x:-x[1])
fig,ax=plt.subplots(figsize=(9,5))
ax.barh([k for k,v in items][::-1],[v for k,v in items][::-1],color=NAVY)
ax.set_title('Figure 1 — Core-term frequency in the 906-page stack (280,535 words)')
ax.set_xlabel('Occurrences')
for i,(k,v) in enumerate(items[::-1]): ax.text(v+15,i,str(v),va='center',fontsize=8)
ax.set_xlim(0,1450); fig.tight_layout(); fig.savefig(figd/'fig1_terms.png'); plt.close()
core=sum(terms[k] for k in ['semantic field','resonance','consciousness','framework','field'])
fig,ax=plt.subplots(figsize=(8,4.5))
cats=['Core-term\nmentions','"defined as"\n(all topics)','"refers to"']
vals=[core,m['defs'],m['refs']]
ax.bar(cats,vals,color=[RED,TEAL,TEAL]); ax.set_yscale('log')
ax.set_title('Figure 2 — Mentions vs. definitions (log scale)\nCore terms named ~160x more often than anything is defined')
ax.set_ylabel('Count (log)')
for i,v in enumerate(vals): ax.text(i,v*1.3,str(v),ha='center',fontweight='bold')
fig.tight_layout(); fig.savefig(figd/'fig2_definitions.png'); plt.close()
fig,ax=plt.subplots(figsize=(9,4.8))
names=['sim_sem\n(SBERT)','diff_mus\n(phonetic)','sim_aud\n(audio)','diff_mood\n(valence-arousal)','sim_top\n(LDA topic)']
r=[-0.65,0.74,-0.48,0.06,-0.13]; sig=[True,True,True,False,False]
ax.bar(names,[abs(x) for x in r],color=[TEAL if s else RED for s in sig])
ax.axhline(0.3,color=GREY,ls='--',lw=1); ax.text(4.4,0.32,'weak-effect zone',fontsize=8,color=GREY,ha='right')
ax.set_ylim(0,0.85); ax.set_ylabel('|r| with human similarity judgment')
ax.set_title("Figure 3 — Kim & Akama metrics (linguistics paper)\nGreen = significant. Red = null. The stack's method (topic recurrence) is the red one.")
for i,(x,s) in enumerate(zip(r,sig)): ax.text(i,abs(x)+0.03,f"r={x}"+("" if s else "\nns"),ha='center',fontsize=8)
fig.tight_layout(); fig.savefig(figd/'fig3_metrics.png'); plt.close()
def box(ax,x,y,w,h,text,fc,ec='#1f3a5f',fs=9,tc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02',fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,color=tc)
fig,ax=plt.subplots(figsize=(10,5.2)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
ax.set_title('Figure 4 — Synset collision: one lemma, five incompatible concepts',fontsize=13,pad=14)
box(ax,0.02,0.42,0.20,0.18,'LEMMA\n"Semantic Field\nCalculus (SFC)"',NAVY,fs=10)
senses=['Sense A\n"science that maps\ngeometry of mind"','Sense B\n"mapping meaning as\ngeometric field"','Sense C\n"theoretical\nphysics"','Sense D\n"forensic\nblueprint"','Sense E\n"fabricated sci-fi\nstring of words"\n(stack\'s own words)']
ys=[0.84,0.66,0.48,0.30,0.12]
for s,y in zip(senses,ys):
    box(ax,0.55,y,0.40,0.13,s,RED,fs=8)
    ax.add_patch(FancyArrowPatch((0.22,0.51),(0.55,y+0.065),arrowstyle='->',mutation_scale=12,color=GREY))
ax.text(0.38,0.04,'WordNet: 1 lemma -> n synsets, each disambiguated.  Stack: 1 lemma -> 5 senses, none disambiguated.',ha='center',fontsize=9,color=RED)
fig.tight_layout(); fig.savefig(figd/'fig4_synset.png'); plt.close()
fig,ax=plt.subplots(figsize=(10,4.8)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
ax.set_title('Figure 5 — Valency failure: causal verbs with empty obligatory slots',fontsize=13,pad=12)
box(ax,0.02,0.40,0.18,0.20,'VERB\n"forces /\nmaps / resolves"',NAVY,fs=10)
slots=[('Agent\n(what acts?)','SFC / Jacob Method\n(swapped freely)',GOLD),('Patient\n(acts on what?)','"the AI" / "field"\n(unstable)',GOLD),('Instrument\n(by what mechanism?)','MISSING',RED),('Measure\n(measured how?)','MISSING',RED),('Falsifier\n(what breaks it?)','MISSING',RED)]
ys=[0.82,0.64,0.46,0.28,0.10]
for (a,b,c),y in zip(slots,ys):
    box(ax,0.32,y,0.26,0.13,a,'#eeeeee',ec=GREY,fs=8,tc='black')
    box(ax,0.66,y,0.30,0.13,b,c,fs=8)
    ax.add_patch(FancyArrowPatch((0.20,0.50),(0.32,y+0.065),arrowstyle='->',mutation_scale=11,color=GREY))
fig.tight_layout(); fig.savefig(figd/'fig5_valency.png'); plt.close()
fig,ax=plt.subplots(figsize=(10,6)); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
ax.set_title('Figure 6 — Lexicalization workflow: turning the stack into knowledge',fontsize=13,pad=12)
steps=[('1. EXTRACT\n280,535 words, 906 pp. raw corpus',NAVY),('2. LEMMATIZE\ncandidate terms + frequencies',TEAL),('3. SYNSET REGISTRY\n1 concept per entry, synonyms + relations',TEAL),('4. HYPERNYM TREE\nis-a hierarchy per claim class',TEAL),('5. FRAME ENTRIES\nvalency slots filled or claim withdrawn',GOLD),('6. METRIC AUDIT\nreport nulls (diff_mood standard)',GOLD),('7. LMF EXPORT\nmachine-readable, versioned lexicon',NAVY)]
y=0.90
for i,(s,c) in enumerate(steps):
    box(ax,0.28,y-0.085,0.42,0.085,s,c,fs=8)
    if i<6: ax.add_patch(FancyArrowPatch((0.49,y-0.085),(0.49,y-0.115),arrowstyle='->',mutation_scale=13,color=GREY))
    y-=0.12
ax.text(0.85,0.50,'Gate at each step:\nterm fails ->\nretire in writing,\nnever silently\nredefine.',ha='center',fontsize=9,color=RED,bbox=dict(boxstyle='round,pad=0.3',fc='#fdf2f2',ec=RED))
fig.tight_layout(); fig.savefig(figd/'fig6_workflow.png'); plt.close()
fig,ax=plt.subplots(figsize=(9,4.2))
labels=['MAS','SER','IPI','BTE/other']; a=[0.25,0.20,0.20,0.35]; b=[0.40,0.30,0.20,0.10]
x=range(4); w=0.36
ax.bar([i-w/2 for i in x],a,width=w,label='CCS v1 (in stack)',color=RED)
ax.bar([i+w/2 for i in x],b,width=w,label='CCS v2 (in stack)',color=NAVY)
ax.set_xticks(list(x)); ax.set_xticklabels(labels); ax.set_ylabel('Weight')
ax.set_title('Figure 7 — CCS exists twice in one stack\nSame name, different weights: scores are not comparable')
ax.legend(); fig.tight_layout(); fig.savefig(figd/'fig7_ccs.png'); plt.close()
# 8 deflection
fig,ax=plt.subplots(figsize=(8,4.2))
d=m['deflect']; names=list(d.keys()); vals=list(d.values())
ax.bar(names,vals,color=[RED,NAVY,NAVY,NAVY]); ax.set_yscale('log'); ax.set_ylabel('Count (log)')
ax.set_title('Figure 8 — Deflection load: questions the AI sends back\n1,055 question marks; missing arguments outsourced to Jacob')
for i,v in enumerate(vals): ax.text(i,v*1.25,str(v),ha='center',fontweight='bold')
fig.tight_layout(); fig.savefig(figd/'fig8_deflection.png'); plt.close()
print('figures done')
