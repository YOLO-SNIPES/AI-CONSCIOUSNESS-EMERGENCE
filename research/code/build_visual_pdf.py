import pathlib
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, KeepTogether
from reportlab.lib.enums import TA_LEFT
base=pathlib.Path.home()/"workspace/your_files/linguistics-teardown"
figd=base/"figures"
out=base/"linguistics-teardown-visual.pdf"
styles=getSampleStyleSheet()
title=ParagraphStyle('t',parent=styles['Title'],fontSize=22,leading=26,spaceAfter=8)
sub=ParagraphStyle('s',parent=styles['BodyText'],fontSize=11,leading=15,spaceAfter=6)
h=ParagraphStyle('h',parent=styles['Heading2'],fontSize=14,leading=17,spaceBefore=14,spaceAfter=6)
body=ParagraphStyle('b',parent=styles['BodyText'],fontSize=10,leading=14,spaceAfter=6)
cap=ParagraphStyle('c',parent=styles['BodyText'],fontSize=9,leading=12.5,textColor='#333333',spaceBefore=4,spaceAfter=10)
mech=ParagraphStyle('m',parent=styles['BodyText'],fontSize=8.5,leading=11.5,textColor='#555555',spaceAfter=10,leftIndent=8)
def P(t,st=body): return Paragraph(t,st)
def fig(name,w=6.8):
    from PIL import Image as PILImage
    p=figd/name; im=PILImage.open(p); iw,ih=im.size
    return Image(str(p),width=w*inch,height=w*inch*ih/iw)
story=[]
story.append(P("The Stack, Torn Apart Visually",title))
story.append(P("906 pages of AI conversation read through a 6-page linguistics paper — graphs, diagrams, token maps, workflows, and five novel transparency metrics invented for this tear-down.",sub))
story.append(P("<b>Lens:</b> <i>Multilingual Lexical &amp; AI Music Knowledge Base</i> — WordNet, BabelNet, FrameNet, ConceptNet, synsets, hypernymy, meronymy, valency, LMF, semantic vs. acoustic tokens, Kim &amp; Akama perception metrics.",body))
story.append(P("<b>Target:</b> <i>READING_MODE_ETIQUETTE</i> stack — 906 pages, 280,535 words, 15,754 sentences (mean 17.7 words).",body))
story.append(P("Mechanistic transparency: how every number was made",h))
story.append(P("Both PDFs were extracted with pdftotext -layout. Term counts are case-insensitive substring counts over the full extracted text. Token contexts are 80-character windows around each 'token(s)' match, classified by keyword rules into five domains (script: token classification in make_token_figures.py inputs; raw classes in token-classes.json). Novel metrics: <b>Semantic Drift Index</b> = Jaccard overlap of ±8-word context sets for a term between adjacent deciles (~90 pages each). <b>Definition Debt</b> = core-term mentions divided by ('defined as' + 'refers to') per decile. <b>Valency Completeness</b> = share of 874 causal sentences (forces/maps/causes/resolves/bridges/drives/produces/generates) containing mechanism, measure, or falsifier markers. <b>Metaphor Mapping Score</b> = share of 872 metaphor-term mentions with an explicit mapping marker within 300 characters. <b>Token Domain Entropy</b> = Shannon entropy over the five token-domain classes. All scripts and JSON outputs sit beside this PDF in the linguistics-teardown folder; every figure can be regenerated from them.",mech))
story.append(P("Part I — The standard cuts, graphed",h))
story.append(KeepTogether([fig('fig1_terms.png'),P("<b>Reading:</b> 'system' (1,255), 'model' (865), 'field' (628) dominate. The vocabulary is broad and generic — high-frequency containers, low-frequency precision. 'metaphor' itself appears only 35 times in a document built on metaphor.",cap)]))
story.append(KeepTogether([fig('fig2_definitions.png'),P("<b>Reading:</b> Core terms are mentioned 1,406 times; anything at all is 'defined as' 10 times. A lexical resource inverts this ratio. The stack names; it does not define.",cap)]))
story.append(KeepTogether([fig('fig7_ccs.png'),P("<b>Reading:</b> CCS weights differ between the stack's two formulas (MAS 0.25 vs 0.40; SER 0.20 vs 0.30). Any CCS score is uninterpretable until one version is retired.",cap)]))
story.append(KeepTogether([fig('fig4_synset.png'),P("<b>Reading:</b> One lemma carries five incompatible senses, including the stack's own hostile sense ('fabricated sci-fi string of words'). WordNet discipline requires disambiguation; the stack never performs it.",cap)]))
story.append(KeepTogether([fig('fig5_valency.png'),P("<b>Reading:</b> Causal verbs fill agent and patient slots unstably and leave instrument, measure, and falsifier empty. Unfilled valency is why the prose feels causal and proves little.",cap)]))
story.append(KeepTogether([fig('fig8_deflection.png'),P("<b>Reading:</b> 1,055 question marks. The AI repeatedly outsources its missing arguments to Jacob ('Would you like' 33×). Frame failure, delegated.",cap)]))
story.append(KeepTogether([fig('fig3_metrics.png'),P("<b>Reading:</b> The paper's own evidence: semantic similarity predicts human judgment (r = −0.65); topic similarity does not (r = −0.13, ns). The stack's proof method — topical recurrence treated as convergence — is the red bar.",cap)]))
story.append(PageBreak())
story.append(P("Part II — The token map",h))
story.append(P("Every token type in both documents, mapped by layer and domain. The paper runs six typed token systems. The stack runs one word across five domains.",body))
story.append(KeepTogether([fig('fig9_token_map.png',7.0),P("<b>Reading:</b> Paper tokens are typed by layer (semantic / acoustic / quantization / prosody / lyric control / text), each with a mechanism and a metric. Stack tokens split into ML-linguistic (90 contexts), metaphorical (36), security/identity (17), browser/DOM (19), and generic untyped (179). The semantic-vs-acoustic distinction — the paper's central token discipline — never appears as a typed pair in the stack.",cap)]))
story.append(KeepTogether([fig('fig10_token_classes.png'),P("<b>Reading:</b> 52% of token contexts are generic ('the token', 'a token'). A term that is mostly untyped cannot carry the theoretical weight the stack loads onto it — token drift, token decay, and token overflow are asked to explain consciousness.",cap)]))
story.append(KeepTogether([fig('fig11_token_workflow.png',7.0),P("<b>Reading:</b> Paper pipeline keeps type at every stage and ends in a metric check. Stack pipeline loses type at stage 2 and ends in a conclusion. The certainty at the end is inherited, not earned.",cap)]))
story.append(PageBreak())
story.append(P("Part III — Novel methods, invented for this tear-down",h))
story.append(P("Five metrics that did not exist before this analysis, each designed to make one invisible failure visible and countable.",body))
story.append(KeepTogether([fig('fig12_drift.png'),P("<b>Semantic Drift Index.</b> Adjacent deciles share only ~5–15% of a core term's context words. 'Field', 'resonance', 'consciousness', and 'token' are stable spellings over moving meanings. A term whose context turns over 92% every 90 pages is not a term; it is a recurring sound.",cap)]))
story.append(KeepTogether([fig('fig13_debt.png'),P("<b>Definition Debt Ledger.</b> Debt peaks at 287 mentions per definition in decile 1; deciles 2, 5, and 8 define nothing at all. Debt never gets paid down — the final decile still runs 30:1.",cap)]))
story.append(KeepTogether([fig('fig14_valency_metaphor.png',7.0),P("<b>Valency Completeness + Metaphor Mapping Score.</b> Of 874 causal sentences, 11.8% name a mechanism, 0.3% name a measure, 0.3% name a falsifier. Of 872 metaphor mentions, 0.8% state a mapping. The stack's causal and metaphorical machinery is 99% uninstrumented.",cap)]))
story.append(KeepTogether([fig('fig15_entropy_ccs.png',7.0),P("<b>Token Domain Entropy + Contradiction Timeline.</b> Token usage sits at 77% of maximum domain disorder — near-random domain assignment. CCS is redefined around page 145 with no version note, and both formulas remain live for the remaining 760 pages.",cap)]))
story.append(PageBreak())
story.append(P("Part IV — The repair workflow",h))
story.append(KeepTogether([fig('fig6_workflow.png',6.4),P("<b>Reading:</b> Seven gated stages from raw corpus to LMF-exportable lexicon. The gate rule matters most: a term that fails a stage is retired in writing, never silently redefined — the exact failure the Contradiction Timeline caught.",cap)]))
story.append(PageBreak())
story.append(P("Part V — The Lexical Audit Framework: scalable, multidisciplinary, reusable",h))
story.append(P("The tear-down above is one run of a general instrument. This part packages it so it can be pointed at any corpus, by any discipline, at any scale — and states plainly where it is strong, where it needs calibration, and what it is worth.",body))
story.append(KeepTogether([fig('fig16_framework_compare.png',7.0),P("<b>Same instrument, both documents.</b> The 6-page paper beats the 906-page stack on definition debt (95.9 vs 0) and token discipline (45.6 vs 28.7) — exactly where a glossary should win. Both score near zero on valency and metaphor mapping, for opposite reasons: the paper makes almost no causal claims (nothing to fill), the stack makes 874 and fills almost none. <b>Calibration lesson:</b> composite scores must be genre-adjusted — Glossary Mode weights debt/token discipline; Argument Mode weights valency/falsifier coverage. Component scores are always reported separately so the composite can never hide a failure.",cap)]))
story.append(KeepTogether([fig('fig17_scalability.png',7.0),P("<b>Scalability.</b> audit.py uses only the Python standard library and processes ~280k words in seconds. Tier 1: one document. Tier 2: book/chat/repo corpora in batch. Tier 3: scheduled organizational audits with dashboards tracking debt and drift over time. Tier 4: field-scale term registries exported in LMF (ISO/TC37) format. Cost is linear in words; value is superlinear, because drift and contradiction only become visible at scale.",cap)]))
story.append(P("Multidisciplinary matrix — who uses which metric, for what",h))
story.append(P("<b>Linguistics / NLP:</b> synset discipline, drift index, LMF export — lexicon building, MT glossaries, LLM evaluation. <b>ML / AI safety:</b> valency completeness and falsifier coverage audit model outputs and research claims before deployment; token-domain entropy flags category conflation in system prompts and specs. <b>Philosophy of science:</b> definition debt and null-reporting operationalize falsifiability — a theory that never reports a null fails the diff_mood standard. <b>Rhetoric / writing:</b> metaphor mapping score and acoustic-vs-semantic ratio measure decoration load in essays, pitches, and policy. <b>Music / lyric platforms:</b> the paper's own sim_sem/diff_mus metrics plus syllable-token discipline feed Hitto/LyricLens-style generation control. <b>Law / compliance:</b> contradiction timelines catch silently redefined terms in contracts and regulations — the CCS failure, in legal dress. <b>Education:</b> students run the auditor on their own drafts; debt and drift become revision targets with numbers attached.",body))
story.append(P("Effectiveness criteria — how we know it works",h))
story.append(P("1. <b>Discrimination:</b> the instrument separates a disciplined glossary from an undisciplined corpus on the components each genre should win (Fig. 16). 2. <b>Reproducibility:</b> every metric is a deterministic function of the text; scripts and JSON ship with the report. 3. <b>Actionability:</b> each metric maps to one repair (debt → write definitions; drift → synset registry; valency → fill slots or withdraw; metaphor → state mappings; entropy → type the tokens). 4. <b>Honesty:</b> nulls and calibration limits are reported in the instrument itself — genre adjustment is a stated requirement, not a footnote. 5. <b>Cost:</b> zero dependencies, seconds per corpus, no API calls — usable on a phone-only workflow via text export.",body))
story.append(P("Implementation roadmap",h))
story.append(P("<b>Now:</b> audit.py + this report (Tier 1–2 ready). <b>Next:</b> genre-calibrated composite weights; HTML dashboard rendering the 17 figures live; synset-registry template (LMF-shaped JSON). <b>Then:</b> scheduled corpus audits (Tier 3) tracking debt/drift deltas between versions — the Contradiction Timeline generalized to any document that changes over time. <b>Field scale:</b> shared term registries so two researchers' 'resonance' can be diffed mechanically instead of argued about.",body))
story.append(P("Verdict",h))
story.append(P("Mechanistically, the stack is a high-volume, low-typing system: 280,535 words, 1,406 core mentions against 10 definitions, 92% semantic drift per decile, 0.3% falsifier coverage, 0.8% metaphor mapping, 77% token-domain disorder, and zero reported nulls. The linguistics paper is six pages long and contains more functioning discipline than the 906 it was used to dissect. What survives: the constraint thesis, Jacob's correction record, and the corpus itself as raw signal. Everything else is conversation that has not yet been made into knowledge — and now, with the workflow above, the conversion path is explicit, gated, and measurable at every step.",body))
SimpleDocTemplate(str(out),pagesize=LETTER,leftMargin=.7*inch,rightMargin=.7*inch,topMargin=.6*inch,bottomMargin=.6*inch,title="Visual Linguistics Tear-Down").build(story)
print(out)
