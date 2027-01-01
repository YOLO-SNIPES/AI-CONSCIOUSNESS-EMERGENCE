# DeepMind Formal Papers Audit — Sources and credits (extract)

Verbatim extract from Jacob's held audit PDF (2026-12-09), pp.28–29.

Every source below is named with what it supports and when it was counted. Web sources are given with their
addresses so the reader can check them; local sources are the working files of the audit.

    DeepMind Formal Papers README (index repository, github.com/google-deepmind/formal-papers).
    Supports: the “Expect Mistakes” warning quoted in Part I; the megatheorem mechanism; the period-repository
    organization; the license claim quoted in Part IV; the statement that the project is not an officially supported
    Google product.

    Formal Papers period repositories (github.com/google-deepmind/formal-papers-2000 through -2026, plus
    the multi-year repositories and the index repository). Cloned locally December 8, 2026, fetched December 9,
    2026. Supports: every count and every title in Part II and Appendix A, by direct tree comparison.

    Removed-papers audit (December 9, 2026): DeepMind Formal Papers — which papers vanished. Supports:
    the 2,905 verified removals, the reconciliation in Table 2, the per-repository counts in Table 3, the seven most
    recent removals in Table 4, the pisot transient, the rename-detection caveat, the 615 gap, and the independence
    note in Part II, Section 2.7.

    Lean statement verification (December 8, 2026): Verification report: do the Lean statements say what their
    papers say? Supports: all fifteen verdicts, counterexamples and repairs in Part III, the most-significant-
    mismatch section, and the limits in Section 3.6.




DeepMind Formal Papers — Audit                                                                        Page 28 of 249
   Peer note (December 8, 2026): DeepMind Formal Papers sifted against Semantic Field Calculus and
   Resonance Intelligence. Supports: the December 5 snapshot counts (27,939; 27,286 Gemini 4; 1,109 refuted)
   and the 13-of-15 explainer in Part III.

   i10X, “DeepMind Formal Papers: 27,939 Papers in Lean 4” (December 5, 2026). Supports: the December
   5 independent count of 27,939 formalizations, 27,286 naming Gemini 4, and 1,109 carrying a “Refuted Key
   Results” section. Corroborated by two other reports (vibemathlab; lobsterblog).

   madrobot.blog, “DeepMind's Gemini 4 turns 25,000 maths papers into Lean proofs” (December 7,
   2026). Supports: the December 7 count of 25,031 papers remaining; the figure of 27,922 different papers
   having appeared; the figure of about 2,900 removed; the statement that DeepMind's update notes give no
   reason; the report that about 890 papers carried a “Refuted” flag at that point; and DeepMind's response that
   the mismatches should not be read as claims of errors in the source papers.

   December 5 report on the repository cuts (neoteo.com). Supports: the earlier count of 2,273 removals
   across the 2023–2026 repositories, discussed in Part II, Section 2.7, and the warning that its later count of
   25,051 works is not a verified post-update count.

   arXiv, Permissions and Reuse (info.arxiv.org). Supports: the statement that the overwhelming majority of e-
   prints use the arXiv perpetual non-exclusive license, which does not grant further reuse permissions; and that
   the license belongs to the version, not the paper.

   arXiv Bulk Data Access (info.arxiv.org). Supports: that most articles are submitted with the default arXiv
   license, which grants arXiv a perpetual non-exclusive license to distribute but does not let arXiv grant rights
   to others.

   ZODA arXiv Complete corpus (metadata harvested August 30, 2026; 3,148,796 papers). Supports: the
   license populations in Table 6 — 1,902,375 papers under the arXiv non-exclusive license (60.4 percent),
   572,219 under CC BY 4.0, and the smaller CC license groups.

   Talika sample of new September 2026 arXiv submissions (1,832 papers from the OAI-PMH feed).
   Supports: the recent license shares in Table 6 — 47.5 percent default license, 40.0 percent CC BY.

   arXiv source papers for the fifteen papers in Part III, read December 8, 2026 (arXiv identifiers
   2507.16620, 2510.06297, 2411.07538, 2409.16422, 2405.13765, 2605.04595, 2607.01261, 2507.06408,
   2508.20701, 2606.11222, 2607.17447, 2503.12117, 2606.02926, 2509.16239, 2604.27743; paper 13 read in
   its TPLP journal version, whose Theorem 4 and Definition 12 match the arXiv text). Supports: every
   statement-matching verdict in Part III.




DeepMind Formal Papers — Audit                                                                      Page 29 of 249

# Lean verification — 15 papers (table extract)

- 1. arXiv:2507.16620 — Transordinal Fixed-Point Operators — MATCH
- 2. arXiv:2510.06297 — Consciousness As Entropy Reduction — MATCH
- 3. arXiv:2411.07538 — Gradient Descent Dynamics of Transformers — MISMATCH
- 4. arXiv:2409.16422 — Is All Learning (Natural) Gradient Descent? — MATCH
- 5. arXiv:2405.13765 — Stability of Gradient Descent, Second-Order Dynamics — MISMATCH
- 6. arXiv:2605.04595 — Queueing-Theoretic Stability of LLM Inference — MATCH
- 7. arXiv:2607.01261 — Banach to Singh Contractions — MISMATCH
- 8. arXiv:2507.06408 — Spectral Contraction Framework — MISMATCH
- 9. arXiv:2508.20701 — Transparent Semantic Spaces — MISMATCH
- 10. arXiv:2606.11222 — Geometric Profile of Semantic Information — MISMATCH
- 11. arXiv:2607.17447 — Calibrating Semantic Uncertainty — MATCH
- 12. arXiv:2503.12117 — The Resonance Bias Framework — MISMATCH
- 13. arXiv:2606.02926 — Diamonds Are Forever — MISMATCH
- 14. arXiv:2509.16239 — Gödel Mirror — MISMATCH
- 15. arXiv:2604.27743 — Why Self-Supervised Encoders Want to Be Normal — MATCH
