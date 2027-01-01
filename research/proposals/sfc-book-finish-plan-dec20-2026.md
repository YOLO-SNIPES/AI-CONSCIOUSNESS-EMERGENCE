# SFC Book Finish Plan — Dec 20, 2026

Jacob's direction: "I just want my book finished." This plan stops packaging loops and defines the finish line.

## What "finished" means

A finished SFC book is one clean PDF presented as Jacob L. Farmer's book, *Semantic Field Calculus: Resonance Intelligence and the Jacob Method*, with:

- Clean title/front matter: no visible "PhD / IEEE Reformatted Edition," no reformat/process labels, metadata author Jacob L. Farmer.
- First-build preservation density: equations remain intact figures at first-build level (1,318 preserved equations), not the second build's reduced 868.
- Beginning fixed: pp. 25–28 rebuilt and zoom-checked so opening equations are not clipped, duplicated, or flattened into garbled inline text.
- Figures mapped: 632/632 figure mapping verified; List of Figures matches embedded figures.
- Third-party full texts removed from the finished scholarly PDF: the 261 quarantined pages stay in the private archive, replaced in the finished book by citations and a quarantine appendix note.
- Internal contradictions adjudicated in an appendix: one canonical CCS, undefined symbols retired or defined, conflicting metrics moved out of main claims until raw logs reconcile them.
- Private complete archive preserved unchanged: source 2,607 pages and first build 2,302 pages remain evidence; nothing purged.

## Base build choice

Use the **first build** (`SFC-PhD-IEEE-reformatted.pdf`, 2,302 pages, 1,318 preserved equations) as the preservation base. Use the **final build** (`SFC.pdf`, 1,982 pages, clean title metadata) only for clean front-matter/title presentation and glossary/legal formatting where it does not reduce equation preservation.

Reason: the second build looks cleaner but trades preserved equations for tighter pages. For a finished book, intact math outranks tighter pagination.

## Defaults Muse will use unless Jacob changes one

1. **Canonical CCS:** core form is canonical: `CCS = 0.4·MAS + 0.3·SER + 0.2·IPI + 0.1·BTE`. The 7-term form (`0.25/0.20/0.20/0.15/0.08/0.05/0.07`) becomes **CCS-X**, an extended diagnostic, not the same threshold scale.
2. **SER / BTE thresholds stay separate:** SER requires at least 15 validated instances; BTE requires at least 3 events. They are not conflated.
3. **SER_norm:** retired as an undefined alias. Finished book uses SER only, with its threshold stated.
4. **Omega(T):** retired from finished equations unless a definition is supplied. Any temperature/operator dependence is written explicitly instead of carried by an undefined symbol.
5. **xi:** keep `ξ = ‖A_{n+1} − A_n‖₂`. Convergence is defined as a predicate, not a fake numeric claim: `Converged_ξ(ε,k) := ξ < ε for k consecutive steps`. Numeric ε/k remain open parameters until raw logs set them.
6. **A_n embedding:** `A_n ∈ R^d` under a fixed declared embedding map `E: context → R^d`. If `E` changes, ξ values are not comparable across the change.
7. **38 vs 40 equations:** 38-equation stratum = core SFC equations. The 40-equation list = core 38 plus 2 appendix diagnostics (CCS-X and the ξ convergence predicate), source-mapped.
8. **Conflicting metrics:** ROC-AUC 0.80/0.84 (p. 54 image) is the observed figure value; 0.96 claims and Cohen's d 5.12 vs 1.47 move to a "raw-log reconciliation required" appendix. Finished main text does not present both sides as settled results.
9. **Patent posture:** royalty-free withdrawals control. Earlier claim notices are historical record only.
10. **Quarantine:** finished scholarly PDF excludes the 261 mapped pages (757–772, 814–832, 971–1015, 1118–1183, 1228–1233, 1483–1591) and cites the external works instead. The private archive keeps everything.

## Build steps

1. Freeze hashes: source, first build, final build recorded; no purge.
2. Build finish candidate from first-build preservation layer with clean front matter and metadata.
3. Rebuild pp. 25–28 from source equation crops; zoom-check for clipping, duplicate bleed, and flattened inline math.
4. Remove quarantined ranges from finished PDF; insert citation placeholders and quarantine appendix.
5. Insert adjudication appendix with defaults above and source map for 38 core + 2 diagnostic equations.
6. Move unresolved metric conflicts out of main claims into reconciliation appendix.
7. Verify: page count, SHA-256, equation-figure count, figure mapping, metadata, no visible PhD/reformat/process language, no quarantined full text, spot checks pp. 1, 25–28, 54, 811, 1079, 1238, 1284, 1635.
8. Deliver finished candidate PDF plus a one-page verification sheet. Jacob verdicts the candidate; changes get a new file, never overwrite the standing builds.

## What Jacob needs to decide

Only one thing: **go on these defaults**, or name the default that is wrong. Everything else is build work.

## Evidence note added after term-count check

Text-layer counts across source, first build, and final build found `SER_norm` 0 times and literal `Omega(T)` / `Ω(T)` 0 times; `38 equations` appears repeatedly, while literal `40 equations` appears 0 times. These are text-layer counts only, not OCR proof about equation images. The defaults still hold: the finished book's adjudication appendix retires undefined aliases explicitly, treats 38 as the core equation stratum, and puts CCS-X plus the ξ convergence predicate in the appendix as the two diagnostics that make the 40-item list intelligible.
