# OUTLINE — DeepMind Formal Papers: Audit of Removed Papers and Lean Statement Verification

Section: Title page
Claim:   This is an independent audit of DeepMind's Formal Papers release, prepared for Jacob, dated December 9, 2026, stating its headline numbers up front.
Source:  removed-papers report (2,905 verified), verification report (6/15 match), peer note counts.

Section: Executive summary
Claim:   Five findings carry the audit: 2,905 papers verified gone with no reason given; 9 of 15 Lean statements mismatch their papers; the collection shrank from ~27,900 to 25,017; every entry was agent-reviewed only with authors never contacted; the permissive-license claim does not survive the arXiv license data.
Source:  removed-papers report; verification-15-papers.md; peer note; fp-readme.md; arXiv license pages and corpus counts.

Section: Part I — The dump
Claim:   DeepMind published ~27,900 AI-generated Lean formalizations with no blog post, no human review, and its own warning to expect mistakes; the counts moved daily.
Source:  peer note §1 (27,939 Dec 5 count, 27,286 Gemini 4, 1,109 refuted); fp-readme.md ("Expect Mistakes", megatheorems, license claim); removed-papers reconciliation (27,324 first-commit, 25,031 Dec 7, 25,017 Dec 9); madrobot Dec 7 article (~890 refuted).

Section: Part II — Removed-papers audit
Claim:   2,905 papers are verified gone by exact tree comparison, named in full; the ~2,900 figure holds; no reason is given anywhere; the removals concentrate in 2021-2026.
Source:  removed-papers.md (method, reconciliation, per-repo counts, 7 recent removals, pisot transient, rename caveat, 615 gap, independence note, gross churn).

Section: Part III — Lean statement verification
Claim:   6 of 15 formalizations match their papers; 9 mismatch, and every mismatch is a refutation of the paper as written, not a translation error; Gödel Mirror is the worst case.
Source:  verification-15-papers.md (all 15 rows with counterexamples and repairs, most-significant-mismatch section, limits); peer note §3 (13-of-15 explainer).

Section: Part IV — License
Claim:   The README's claim that only permissively licensed works were formalized is the load-bearing legal claim, and the arXiv license data cuts against it; a formalization is a derivative work; the removals may be license cleanup, but that is inference, not fact.
Source:  fp-readme.md (license claim); arXiv license/reuse pages; ZODA arXiv-complete corpus license counts; Talika September 2026 sample.

Section: Sources and credits
Claim:   Every source is named with what it supports and when it was counted.
Source:  all sources above, with dates.

Section: Appendix A — The full removed-papers list
Claim:   All 2,905 removed papers, verbatim from DeepMind's own formalization.yaml records, grouped by repo and year.
Source:  removed-papers.md full list, converted programmatically, count verified at 2,905.

Section: Limits and what could not be verified
Claim:   Four things stay unverified: why any paper was removed; the 27,939 vs 27,324 gap; transients between snapshots; whether any removed formalization was itself flawed. The 15-paper check does not generalize.
Source:  removed-papers.md "What could NOT be verified"; verification-15-papers.md "Limits".
