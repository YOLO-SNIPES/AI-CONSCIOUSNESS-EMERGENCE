# Reviewer packet

## Purpose

This packet routes review to checkable points. It separates three kinds of comments:

1. **Definition defects** — a term is used before it is defined, or one symbol carries two meanings.
2. **Formalization checkpoints** — a construct needs a type, domain, threshold, convergence predicate, or measurement protocol before it can be tested.
3. **Evidence questions** — a claim needs a log, dataset, derivation, or citation to move from assertion to support.

## Priority checkpoints

- **ξ / state-change distance:** ξ is presented as ‖Aₙ₊₁ − Aₙ‖₂. Review should identify the embedding space for Aₙ, the norm's domain, and the convergence predicate: threshold ε, consecutive-step count k, and failure behavior when ξ oscillates.
- **CCS forms:** the record contains a compact CCS form and an expanded diagnostic form. Review should state whether they are one score at two resolutions or two scores that must not share one threshold scale.
- **SER and BTE:** review should separate event counts, validated-instance counts, and thresholds so stability claims can be replicated from logs.
- **Undefined or unstable terms:** any term that cannot be located in the glossary or a defining section should be flagged by page and line context.
- **Figure/equation preservation:** equations and charts are preserved as visual units in the candidate. Reviewers should flag any symbol that appears altered, clipped, or inconsistent with surrounding prose.
- **Claim strength:** mark claims as definition, model, empirical observation, inference, or metaphor. The strongest review improves the boundary between those categories.

## Comment format

Please include: candidate page, section or figure/equation label if visible, quoted phrase or symbol, the defect type, and the smallest correction that would make the point checkable.

## What not to send

General praise, general dismissal, and rewritten theory without page-anchored defects do not improve the record. The useful review is specific enough that the author can accept, reject, or repair it point by point.
