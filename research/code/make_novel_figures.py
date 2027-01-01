import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json,pathlib
base=pathlib.Path.home()/"workspace/your_files/linguistics-teardown"
figd=base/"figures"
n=json.loads((base/'novel-metrics.json').read_text())
plt.rcParams.update({'font.size':10,'figure.dpi':200})
NAVY='#1f3a5f'; RED='#b03a2e'; TEAL='#1f7a6d'; GOLD='#b8860b'; GREY='#666666'
# Fig12 semantic drift
fig,ax=plt.subplots(figsize=(10,4.8))
x=list(range(1,10))
for term,c in [('field',NAVY),('resonance',RED),('consciousness',TEAL),('token',GOLD)]:
    ax.plot(x,n['drift'][term],marker='o',label=term,color=c,lw=2)
ax.axhline(0.5,color=GREY,ls='--',lw=1); ax.text(9,0.52,'stable-meaning reference (0.5)',fontsize=8,color=GREY,ha='right')
ax.set_xticks(x); ax.set_xticklabels([f"{i}->{i+1}" for i in x]); ax.set_ylim(0,0.6)
ax.set_xlabel('Adjacent deciles of the stack (~90 pages each)'); ax.set_ylabel('Context-word Jaccard overlap')
ax.set_title('Figure 12 — NOVEL: Semantic Drift Index\nCore terms keep only ~8% of their context between deciles: the words stay, the meanings move')
ax.legend(ncol=4,fontsize=8); fig.tight_layout(); fig.savefig(figd/'fig12_drift.png'); plt.close()
# Fig13 definition debt
fig,ax=plt.subplots(figsize=(10,4.6))
dec=list(range(1,11)); mentions=[d[0] for d in n['debt']]; defs=[d[1] for d in n['debt']]
ax.bar(dec,mentions,color=RED,alpha=.85,label='Core-term mentions')
ax.bar(dec,[d*20 for d in defs],color=TEAL,label='Definitions x20 (scaled to be visible)')
ax.set_xlabel('Decile of stack'); ax.set_ylabel('Count')
ax.set_title('Figure 13 — NOVEL: Definition Debt Ledger\nDebt peaks at 287 mentions per definition; three deciles define nothing at all')
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(figd/'fig13_debt.png'); plt.close()
# Fig14 valency completeness + metaphor mapping
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11,4.6))
slots=['Mechanism\nslot','Measure\nslot','Falsifier\nslot']; vals=[n['valency_fill_pct']['mechanism'],n['valency_fill_pct']['measure'],n['valency_fill_pct']['falsifier']]
ax1.bar(slots,vals,color=[GOLD,RED,RED]); ax1.set_ylim(0,100); ax1.set_ylabel('% of 874 causal sentences filling slot')
ax1.set_title('Figure 14a — NOVEL: Valency Completeness\nCausal claims almost never state\nhow they would be measured or broken')
for i,v in enumerate(vals): ax1.text(i,v+2,f"{v}%",ha='center',fontweight='bold')
ax2.bar(['Metaphor mentions\nwith explicit mapping','Without mapping'],[n['metaphor_mapped_pct'],100-n['metaphor_mapped_pct']],color=[TEAL,RED])
ax2.set_ylim(0,100); ax2.set_ylabel('% of 872 metaphor mentions')
ax2.set_title('Figure 14b — NOVEL: Metaphor Mapping Score\n0.8% of metaphors state\nwhat corresponds to what')
fig.tight_layout(); fig.savefig(figd/'fig14_valency_metaphor.png'); plt.close()
# Fig15 token entropy gauge + CCS timeline
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11,4.4))
ax1.barh(['Token Domain\nEntropy'],[n['token_entropy_pct_max']],color=RED,height=.45)
ax1.set_xlim(0,100); ax1.set_xlabel('% of maximum disorder (5 domains)')
ax1.set_title('Figure 15a — NOVEL: Token Domain Entropy\n1.79 bits = 77% of max: "token" is\nnearly domain-random in the stack')
ax1.text(38,0,'77%',fontsize=13,fontweight='bold',color='white',va='center')
pages=n['ccs_pages']
ax2.scatter(pages,[1,1,2],s=140,color=[RED,RED,NAVY],zorder=3)
ax2.set_yticks([1,2]); ax2.set_yticklabels(['CCS v1\n0.25/0.20/0.20','CCS v2\n0.40/0.30/0.20'])
ax2.set_xlabel('Approximate page in stack'); ax2.set_xlim(0,906)
ax2.set_title('Figure 15b — NOVEL: Contradiction Timeline\nCCS redefined by p.145 with no\nversion note; both formulas live on')
for p,y in zip(pages,[1,1,2]): ax2.annotate(f'p.{p}',(p,y),textcoords='offset points',xytext=(0,10),ha='center',fontsize=8)
fig.tight_layout(); fig.savefig(figd/'fig15_entropy_ccs.png'); plt.close()
print('novel figures done')
