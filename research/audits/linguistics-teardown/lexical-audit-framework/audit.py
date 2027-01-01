#!/usr/bin/env python3
"""Lexical Audit Framework (LAF) — reusable corpus auditor.
Usage: python audit.py <textfile> [--core term1,term2,...] [--out report.json]
Computes: term frequencies, definition debt, semantic drift index,
valency completeness, metaphor mapping score, token domain entropy,
deflection load, and a composite Lexical Health Score (0-100).
No external dependencies beyond the standard library.
"""
import re, math, json, argparse, collections, pathlib

def load(p): return pathlib.Path(p).read_text(errors='ignore')
def jaccard(a,b): return len(a&b)/max(len(a|b),1)
def ctxwords(chunk,term,win=8):
    ws=chunk.split(); s=set()
    for i,w in enumerate(ws):
        if term in w: s.update(ws[max(0,i-win):i+win])
    return s
def entropy(counts):
    tot=sum(counts.values())
    if tot==0: return 0.0,0.0
    H=-sum((v/tot)*math.log2(v/tot) for v in counts.values() if v)
    return round(H,3), round(H/math.log2(max(len(counts),2))*100,1)

def audit(text, core):
    low=text.lower(); words=text.split(); n=len(words)
    terms={c:low.count(c) for c in core}
    chunks=[low[i*len(low)//10:(i+1)*len(low)//10] for i in range(10)]
    debt=[]
    for c in chunks:
        mentions=sum(c.count(k) for k in core); defs=c.count('defined as')+c.count('refers to')
        debt.append({'mentions':mentions,'definitions':defs,'ratio':round(mentions/max(defs,1),1)})
    drift={}
    for term in core[:6]:
        sets=[ctxwords(c,term) for c in chunks]
        drift[term]=[round(jaccard(a,b),3) for a,b in zip(sets,sets[1:])]
    drift_mean=round(sum(sum(v) for v in drift.values())/max(sum(len(v) for v in drift.values()),1),3)
    sents=re.split(r'[.!?]+',text)
    causal=[s for s in sents if re.search(r'\b(forces?|maps?|causes?|resolves?|bridges?|drives?|produces?|generates?|leads? to|results? in)\b',s,re.I)]
    slotkw={'mechanism':r'\b(via|through|by means|mechanism|because)\b','measure':r'\b(measured|metric|score|rate|%|r\s*=|p\s*[<=>])\b','falsifier':r'\b(if not|fails? when|would break|falsif|unless)\b'}
    valency={k:round(sum(1 for s in causal if re.search(p,s,re.I))/max(len(causal),1)*100,1) for k,p in slotkw.items()}
    metaphors=['resonance','frequency','energy','field','landscape','realm','journey','architecture','ecosystem','lens']
    mapped=total=0
    for mterm in metaphors:
        for m in re.finditer(re.escape(mterm),low):
            total+=1
            if re.search(r'\b(corresponds|maps to|analogous|equivalent to|defined as|measured by)\b',low[m.start():m.start()+300]): mapped+=1
    ctxs=re.findall(r'.{0,80}\btokens?\b.{0,80}',text,re.I|re.S)
    def cls(c):
        c=c.lower()
        if any(k in c for k in ['cookie','trust token','identity token','tracking','cryptograph','auth','session']): return 'security'
        if any(k in c for k in ['omnibox','dom','accessib','browser','url']): return 'browser'
        if any(k in c for k in ['drift','decay','qualia','exist','conscious','overflow','anomaly']): return 'metaphorical'
        if any(k in c for k in ['predict','distribution','probability','attention','positional','sequence','context window','transformer','embedding']): return 'ml'
        return 'generic'
    tcounts=collections.Counter(cls(c) for c in ctxs)
    H,Hpct=entropy(dict(tcounts))
    deflect={'question_marks':text.count('?'),'would_you_like':text.count('Would you like'),'let_me_know':text.count('Let me know')}
    # Lexical Health Score: weighted, each component 0-100, higher = healthier
    debt_score=max(0,100-min(sum(d['ratio'] for d in debt)/10,100))
    drift_score=min(drift_mean*200,100)
    valency_score=sum(valency.values())/3
    metaphor_score=(mapped/max(total,1)*100)*5
    token_score=max(0,100-Hpct)
    health=round(0.25*debt_score+0.25*drift_score+0.25*valency_score+0.15*min(metaphor_score,100)+0.10*token_score,1)
    return {'words':n,'sentences':len([s for s in sents if len(s.split())>2]),'terms':terms,
            'definition_debt_by_decile':debt,'semantic_drift':drift,'drift_mean_jaccard':drift_mean,
            'causal_sentences':len(causal),'valency_fill_pct':valency,
            'metaphor_mentions':total,'metaphor_mapped':mapped,'metaphor_mapped_pct':round(mapped/max(total,1)*100,2),
            'token_contexts':len(ctxs),'token_classes':dict(tcounts),'token_entropy_bits':H,'token_entropy_pct_max':Hpct,
            'deflection':deflect,'lexical_health_score':health,
            'components':{'debt':round(debt_score,1),'drift':round(drift_score,1),'valency':round(valency_score,1),'metaphor':round(min(metaphor_score,100),1),'token':round(token_score,1)}}

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('--core',default='semantic field,resonance,consciousness,framework,field,emergence,token')
    ap.add_argument('--out',default=''); a=ap.parse_args()
    r=audit(load(a.file),[c.strip() for c in a.core.split(',')])
    print(json.dumps(r,indent=2))
    if a.out: pathlib.Path(a.out).write_text(json.dumps(r,indent=2))
