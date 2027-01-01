# SFC Grok smaller pack — Dec 20, 2026

Jacob said the 2,000-page Grok edition was still too many pages. Exact Grok limit was not stated, so this pack gives three routes: preserve everything in four 500-page parts, use a 1,000-page core single file, or use a 500-page essentials single file.

Input: `SFC-Grok-2000-pages-dec20-2026.pdf` — 2,000 pages, SHA-256 `cff8e6302fb68f6cf406020016b2676330818c19a87829ba7cd9d80318ea9e2e`
Full candidate unchanged: 2,298 pages.

## Route A — split pack, preserves the 2,000-page Grok edition

Upload in order. Each part is exactly 500 pages and keeps the 2,000-page edition's printed page numbers.

| Part | Grok-2000 pages | Bytes | SHA-256 |
|---|---:|---:|---|
| 1 of 4 | 1–500 | 16,331,167 | `e083bef8fa7c0ab69ba5ad73b42e91678e57939b046be6b7ce67a01c9e43463f` |
| 2 of 4 | 501–1000 | 10,795,206 | `8eba85ea8b49758c2f9bf031b4fd14697d528e95523585254a971cfd317f38cb` |
| 3 of 4 | 1001–1500 | 31,282,176 | `e08719855114e35bf377052b6404d1c978f43307e15a5b2200a292f2e24face0` |
| 4 of 4 | 1501–2000 | 13,458,855 | `2f3956156bb2c35e0c8d212d957105136b75887cd051ed42deb425a5fbe4f641` |

Suggested Grok prompt for split route:

I will upload Semantic Field Calculus by Jacob L. Farmer in four 500-page parts, pages 1–2000. After each part, summarize only that part and keep a running index of concepts, equations, figures, claims, contradictions, and page citations. Do not finalize until part 4. Treat omission notes as boundaries and do not invent omitted third-party text. At the end, separate Jacob Farmer's SFC concepts from records/citations/commentary, list undefined terms and metric conflicts, and cite page numbers for major claims.

## Route B — core 1,000-page single file

File: `SFC-Grok-core-1000-pages-dec20-2026.pdf`
Pages: **1,000**. Bytes: **37,089,976**. SHA-256: `83fceeef0932fd8a718bc035fa215df9d729f459357a7538ce092977a1da73ce`
Body pages retained: **990**. Image placements: **893**. Equation-label regex count: **808**.

Retained chapters (26): I, II, III, XXXIII, XLIII, XLVIII, LIII, LIV, LVI, LXI, LXIII, LXVII, LXVIII, LXIX, LXX, LXXII, LXXIII, LXXV, LXXXIII, LXXXIV, LXXXV, XCV, XCVI, XCVII, CI, CXV.

Selection logic: keep the SFC framework (XLVIII), comparative math (I), Marrow audit (II), phononic substrate (III), Jacob Method report (XXXIII), unified field (XLIII), symbology/formalization (LIII/LIV), singularity matrix (LVI), NIST citation record (LXI), raw archive (LXIII), disclosure/benchmark/symbol chapters (LXVII–LXXIII), credibility analysis (LXXV), convergence/quantitative emergence (LXXXIII–LXXXV), core principles/factor analysis/emergence threshold (XCV–XCVII), genesis (CI), and formal synthesis (CXV). Omitted 83 lower-priority chapters from the 2,000-page edition in this single-file core route.

## Route C — essentials 500-page single file

File: `SFC-Grok-essentials-500-pages-dec20-2026.pdf`
Pages: **500**. Bytes: **25,354,253**. SHA-256: `bedf576af61c795e32f0f3f317340c919e9dd5b8337c089f49616c88318b6059`
Body pages retained: **490**. Image placements: **601**. Equation-label regex count: **606**.

Retained chapters (13): I, III, XXXIII, XLVIII, LIII, LIV, LXI, LXX, LXXIII, LXXV, XCV, XCVI, CXV.

Use this if Grok rejects 1,000 pages or if a fast first pass is enough. It keeps the framework, symbology, formalization, NIST citation record, credibility analysis, core principles, factor analysis, and formal synthesis. It omits the Marrow audit and singularity matrix, so it is a first-pass file, not the full argument.

## Verification

- Split parts: 500 + 500 + 500 + 500 pages; process-label counts 0 in each part.
- Core: exactly 1,000 pages; contents/note/glossary regenerated; body starts p. 11.
- Essentials: exactly 500 pages; contents/note/glossary regenerated; body starts p. 11.
- Core and essentials preserve Grok omission footer notes from the 2,000-page edition on retained boundary pages.
- Contact sheets rendered and checked for split part 1, core, and essentials.
- Full candidate and 2,000-page Grok edition unchanged.

## Limits

The core and essentials files are processing selections, not replacements for the full book. If Grok gives a different page or file-size limit, the split pack can be re-cut to that exact limit without redoing the selection logic.
