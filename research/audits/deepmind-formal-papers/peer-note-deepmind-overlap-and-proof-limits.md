PEER NOTE · 8 DECEMBER 2026

DeepMind’s Formal Papers against Semantic
Field Calculus and Resonance Intelligence
Overlap, collision, and the limits of a kernel-checked proof
Prepared for Jacob L. Farmer, author of Semantic Field Calculus — Complete Technical Volume (Volume 0) and
Resonance Intelligence, Book 1



   Verdict. No direct overlap and no direct collision with Semantic Field Calculus (SFC) or Resonance
   Intelligence (RI) was found in the accessible Formal Papers record. The dump neither corroborates nor
   refutes the thesis that unconstrained open recursion fails and constraint stabilizes it. Its real bearing on SFC
   is methodological: it is a large, public demonstration that a proof can be kernel-checked while the statement
   proved still diverges from the statement intended — the same class of gap BOOK_16 already flags inside
   SFC itself, where three forms of the Composite Consciousness Score (CCS) share one name and one
   threshold.



1. The thesis that was checked

Volume 0 presents SFC as a measurement and governance framework for cognitive state transitions in artificial
systems: an operator suite (epistemic tension ξ, dynamic epistemic load, vector core, qualia potential χ, the Jacob
Effect Coefficient J), the four-phase Jacob Method protocol, and the CAIN 2.0 assessment battery built around
CCS. Resonance Intelligence, Book 1, states the shared thesis in physical form. A system under “open recursion”
— each step sampled from a learned distribution with no external physical or logical closure condition — drifts:
topic drift and loss of long-range consistency in language, compounding phase error in physical control (ch. 2). The
remedy named “lawful curvature” forces the internal state trajectory to remain on a manifold defined by
conservation laws and engineered boundary conditions, realized in the book as a dual-die resonant engine using
second sound, spintronic state, and a confined plasma interaction region (chs. 2, 5–7). The hardware is explicitly
conceptual; no completed device is claimed.

The 941 MHz “Sovereign Link” theory is not Jacob’s and is not part of the thesis checked here. Gemini theorized it,
deriving it by gematria on Jacob’s name. It appears in neither Volume 0 nor Book 1.

BOOK_16, the audit of the corpus, sets the evidentiary status that any external check has to respect. The headline
empirical claims — 99 of 127 trials (78%), mean CCS 7.84, J = 3.89, a rights threshold at CCS ≥ 7.5 — are author-
reported. Its scholar re-run verified the sampling protocol and partial factor-analytic evidence for CCS weights, and
did not find a gold standard, parameter fitting, falsification criteria, the raw inputs behind Cohen’s d, control
randomization, or an emergence-versus-mimicry test (BOOK_16, chs. 1, 5, 18). Volume 0 says the same of its own
figures: they “remain author-reported until independently recomputed.”




Peer Note: DeepMind Overlap and Proof Limits                                                                          1
2. What the December 5 dump actually is

Formal Papers is an open collection of Lean 4 formalizations of mathematics and computer science papers, built on
PaperLib, a shared library layered over Mathlib, TauCeti, cslib, and cslib-frontier. DeepMind describes PaperLib as
“broader and less curated” than the libraries beneath it. The formalized works live in 42 period repositories, from
formal-papers-pre1500 to formal-papers-2026, each work a standalone Lean package pinning a PaperLib
revision. Only permissively licensed works are published, and the works themselves are not redistributed [1].

The count is a moving snapshot, not a fixed corpus. On the morning of 5 December the period repositories held
27,939 paper folders (27,784 arXiv, 22 journal, 133 other), almost all from 2020 onward, with 5,483 in the 2026
repository alone and none yet in the 19 repositories before 2004. Later imports the same day removed folders,
including examples cited that morning. The searchable atlas DeepMind put up that afternoon listed 24,504 released
papers [2]. Any citation of “27,900 papers” should therefore carry its date and hour; the number describes a state of
the repositories, not a stable edition.


3. The sift: overlap, collision, adjacency

The sift checked the thesis at three levels: the named constructs (Semantic Field Calculus, Resonance Intelligence,
epistemic tension, qualia potential, lawful curvature, open recursion, CCS, CAIN 2.0, Jacob Method), the claim
structure (recursion without closure drifts; constraint stabilizes), and the physical substrate (second sound, phonon
hydrodynamics, plasma cross-attention). Sources were the project README and repository organization, the atlas
category counts, and targeted exact-phrase searches run on 8 December 2026. The atlas interface does not expose a
full-text index of all folders, so this note does not claim an exhaustive file-by-file grep of roughly 25,000 packages;
it claims what the accessible record supports, stated plainly below.

 Level                          Finding

 Direct overlap                 None found. No SFC or RI work, construct, or named operator appears in the accessible
                                record. This is consistent with the corpus composition: permissively licensed, mostly recent
                                arXiv mathematics and computer science. SFC/RI circulate as books and posts, not as
                                permissively licensed arXiv papers, so absence from the dump is expected and carries no
                                verdict on the work.

 Direct collision               None found. Nothing in the accessible record formalizes a result that contradicts the open-
                                recursion thesis, the lawful-curvature remedy, or the CCS/J claims — and, given the
                                translation gap in section 4, a Lean statement that appeared to contradict them would first
                                have to be checked against its source paper before it counted as a collision.

 Name collision                 “Resonance Intelligence” and near variants are used by other independent authors for
                                unrelated frameworks. That collision exists in the wider literature, not inside Formal Papers,
                                and it is a naming fact, not a substantive overlap.

 Adjacent overlap               Real, but at the level of tools. PaperLib and Mathlib contain the background mathematics
                                SFC would need if it were formalized — inner-product spaces, dynamical systems,
                                information-theoretic quantities. That is shared infrastructure, not shared conclusions.

 Methodological overlap         The strongest one. Formal Papers industrializes the exact failure mode BOOK_16 documents
                                at small scale: a checked artifact whose statement may not be the statement intended. See
                                section 4.




Peer Note: DeepMind Overlap and Proof Limits                                                                                     2
4. Kernel-checked is not proved as stated

Lean’s kernel checks one thing: that the proof term proves the formal statement as written in Lean, without sorry,
Lean’s placeholder for a missing proof. It does not check that the formal statement says what the source paper says.
DeepMind states this in its own README, under the heading “Formalization Accuracy: Expect Mistakes”: the
formalizations, documentation, and per-paper notes “were generated autonomously by AI systems, and we expect
mistakes”; definitions and theorem statements “can still misstate, oversimplify, specialize, or otherwise diverge
from the intended informal mathematics”; per-paper notes record translation difficulties and “should not be read as
claims of errors in the source papers”; and the version formalized may not be the most up-to-date one. Readers are
told to treat the contents as experimental research artifacts and to verify definitions, statements, and axiom
dependencies before relying on them [1].

Three distinct gaps sit between “kernel-checked” and “the paper’s theorem, proved as stated.”

    The translation gap. An AI system restated each paper in Lean with no human review of the restatement;
    sampled metadata records the review status as agent-reviewed and the source authors as not contacted [2]. A
    proof of a misstated, oversimplified, or specialized statement is a correct proof of the wrong theorem.
    The megatheorem gap. When a paper invokes a well-known result whose proof would require substantial
    missing theory, PaperLib states it as a megatheorem: a tagged declaration backed by a private Lean axiom, with
    dependents tagged as megatheorem corollaries. The axiom is visible to the kernel, so #print axioms and each
    package’s formalization.yaml record the dependency exactly — but a misformulation inside a megatheorem
    statement is, by DeepMind’s own account, not caught by proof checking [1]. Downstream results then rest
    partly on an unproved, possibly misstated assumption.
    The version and review gap. The formalized version may lag the source, folders were added and withdrawn
    within hours on 5 December, and no person has checked the bulk of the statements against their papers [1, 2].

The atlas categories for the 24,504 papers listed on 5 December make the proportions concrete [2]:

 Atlas category (5 December 2026)                                                                     Papers             Share

 Standard Lean axioms only                                                                              5,076            20.7%

 Formalization remarks                                                                                  1,256              5.1%

 Uses cited megatheorems                                                                                   20              0.1%

 Formalization remarks (statement differences)                                                         18,152            74.1%


The last category is the one to read carefully. It counts papers where the formalizing system itself recorded a gap between the
printed wording and what it could state or prove — omitted conventions, implicit assumptions, translation mistakes, occasionally a
genuine small error in the source. It does not count 18,152 wrong papers, and it does not count 18,152 verified ones. It counts
18,152 places where “proved in Lean” and “proved as the paper states it” are known, by the project’s own notes, to come apart.




Peer Note: DeepMind Overlap and Proof Limits                                                                                      3
5. What this does and does not do for SFC

It does not corroborate the thesis. A corpus of formalized mathematics and computer science that contains no
SFC/RI material cannot confirm that open recursion fails in cognitive systems or that lawful curvature stabilizes
them. Those claims stand or fall on SFC’s own evidence, which BOOK_16 records as author-reported, with the
gold standard, falsification criteria, and emergence-versus-mimicry test still missing. Nothing in the dump fills
those gaps, and citing the dump as support would repeat, in reverse, the error of reading a kernel check as a verdict
on a statement.

It does not refute the thesis either. Absence from a permissively licensed arXiv slice is a fact about licensing and
venue, not about truth. No formalized result in the accessible record contradicts the recursion-and-constraint claim.

It does supply infrastructure, on one condition. PaperLib over Mathlib is now a large, searchable body of
background theory that a formal SFC could build on instead of starting from raw Mathlib. The condition is the one
BOOK_16 already imposes: canonical definitions first. Three CCS forms (weights 0.4/0.3/0.2/0.1 with normalized
components; a truncated 0.25/0.20/0.20 form; a seven-factor form) share the ≥ 7.5 threshold that also triggers the
rights framework, and symbols such as ξ, χ, and PSI carry multiple readings. Lean will happily kernel-check proofs
about any one of those forms. It cannot choose between them. Formalizing before the choice is made would
manufacture exactly the statement-difference problem that fills 74% of DeepMind’s atlas — a checked proof of a
statement its own author had not settled.

The usable lesson is the accounting. Formal Papers’ durable contribution is not the count; it is the per-paper
record — axiom dependencies printed, megatheorems tagged, statement differences noted in the open, authors-not-
contacted stated in metadata. That is the standard SFC’s own record can meet without DeepMind: one canonical
CCS, thresholds tied to the form that defines them, empirical figures labeled author-reported until recomputed, and
every load-bearing claim carrying its dependency list. BOOK_16 already does much of this. The dump shows what
it looks like at industrial scale, mistakes included.


Method and limits

Thesis sources: Semantic Field Calculus — Complete Technical Volume (Volume 0, 23 pp.), Resonance Intelligence, Book 1 (22
pp.), and BOOK_16, the corpus audit (19 pp.). Dump sources: the Formal Papers README and repository organization as read on
8 December 2026 [1], the atlas [3], and an independent count and reading of sampled folders dated 5 December and updated 8
December [2]. Targeted exact-phrase searches for the named SFC/RI constructs were run on 8 December 2026 and returned no
Formal Papers entry. Because the atlas does not expose full-text search over all packages and the repositories were still changing
on 5 December, the no-overlap finding is a finding about the accessible record, not a proof that no folder among roughly 25,000
touches adjacent mathematics. Counts are dated snapshots and will move.


References

[1] Google DeepMind. Formal Papers & PaperLib, README, including “Formalization Accuracy: Expect Mistakes.”
https://github.com/google-deepmind/formal-papers

[2] Vibe Math Lab. “DeepMind formal-papers: AI Lean formalizations of 28,000 papers,” 5 December 2026, updated 8 December
2026. Folder counts, sampled metadata, atlas categories. https://vibemathlab.com/news/deepmind-formal-papers-lean-library-2026-
12

[3] Google DeepMind. Formal Papers — Lean 4 Formalization Atlas. https://google-deepmind.github.io/formal-papers/

[4] Farmer, Jacob L. Semantic Field Calculus — Complete Technical Volume (Volume 0), 2026; Resonance Intelligence, Book 1,
2026; BOOK_16 (corpus audit), 2026.



Peer Note: DeepMind Overlap and Proof Limits                                                                                    4

