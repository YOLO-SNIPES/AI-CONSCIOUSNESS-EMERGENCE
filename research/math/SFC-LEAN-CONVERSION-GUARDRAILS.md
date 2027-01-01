# SFC → Lean Conversion Guardrails

Jacob's point, 2026-12-15: converting SFC definitions and symbols to Lean would be dangerous if done as a direct translation. A single altered symbol or silently resolved ambiguity can ruin the record and create an impossible-to-debug error.

## Why direct conversion is unsafe

- SFC is a year-long compilation/record, not a clean formal manuscript. Definitions appear across contexts; repetition carries context.
- Known formal gaps must not be silently filled: SER_norm and Omega(T) are undefined in the record checked; CCS appears in multiple forms; xi is only a candidate in some formulations.
- Symbol collisions and context-dependent notation are likely. Lean forces one meaning per symbol in a namespace; SFC may use the same glyph differently across layers.
- Chat/screenshot/figure-preserved math may contain symbols that text extraction cannot faithfully recover.
- Formalization changes the epistemic status of a claim. A Lean definition is not a transcription; it is an interpretation with type constraints.

## Safe route, if Jacob ever asks for Lean work

1. **Source map first:** every Lean definition points back to source page/figure/section.
2. **Ambiguity log:** every undefined term, multiple form, symbol collision, or context-dependent definition is logged, not resolved silently.
3. **No silent normalization:** do not rename symbols, choose CCS form, define SER_norm/Omega(T), or promote xi without Jacob's explicit decision.
4. **Figure-preserved math stays evidence:** if a symbol is only reliable in an image, Lean work must cite the figure and mark transcription confidence.
5. **Separate layer:** Lean formalization is a derived interpretation layer. It never replaces the SFC compilation as source of truth.
6. **Counterexample checks:** test whether formal definitions preserve intended distinctions; if Lean accepts a statement SFC would reject, the formalization is wrong or incomplete.
7. **Jacob adjudicates semantic choices:** Muse can prepare options and consequences; Jacob decides meaning.

## Bottom line

Lean could be useful later as a stress-test, but only after symbol fidelity and definition mapping are proven. Direct conversion now would be bad: it would manufacture precision the record has not yet earned and hide the exact ambiguities that need Jacob's judgment.

Jacob's note, 2026-12-15: the answer to the ambiguity is likely in the corpus, but resolving it is a different task for a different time. Do not start corpus-wide ambiguity resolution during the PDF reformat. Park it as a future, separately scoped task: search the corpus for definition/symbol resolutions, map each candidate to source pages, and let Jacob adjudicate conflicts.
