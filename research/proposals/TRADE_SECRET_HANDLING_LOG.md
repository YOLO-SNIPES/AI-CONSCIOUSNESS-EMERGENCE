# SFC Trade-Secret Handling Log

Created: 2026-12-15 18:45 CST
Owner: Jacob · YOLO SNIPES
Work: PhD/IEEE reformat of SFC manuscript

## Handling rules applied
- Source treated as confidential/trade-secret-sensitive.
- No public posting, no GitHub upload, no email, no external file host, no browser upload for this reformat task.
- Processing limited to Jacob's Muse workspace for the requested reformat.
- Intermediate extracted text and figure crops exist only to rebuild layout without splitting charts/tables/equations.
- After final verification, intermediates should be purged if Jacob confirms purge, leaving source + final PDF + this log.

## Hashes recorded 2026-12-15 18:45 CST
- Source PDF SHA-256: f99538f3242bbdb69c1cd5fb64c8778171722eff5013d1fa143d50d628337f10
  - Path: ~/workspace/user/files/SFC_261115_122930_0_pkko.PDF
- Reformatted PDF SHA-256 at log time: 198f1608c266e4daa9b53a6ef07110f978aa102cda4bec03a2f08a465a3d4e4b
  - Path: ~/workspace/your_files/sfc-reformat/SFC-PhD-IEEE-reformatted.pdf
  - Note: hash must be refreshed after final verification rebuild.

## Permissions tightened
- Reformatted PDF and content.json set to owner-only read/write (600) on 2026-12-15.
- Figure crop files set to owner-only read/write (600) on 2026-12-15.

## Legal note
This log is a handling record, not legal advice. Trade-secret status depends on secrecy, value from not being generally known, and reasonable measures under the circumstances. Limited confidential handling is different from public disclosure; platform terms and training/logging settings still matter.

## Final verification refresh — 2026-12-15

- Final PDF: `~/workspace/your_files/sfc-reformat/SFC-PhD-IEEE-reformatted.pdf`
  - Pages: 2,303
  - File size: 97,620,907 bytes
  - SHA-256: 16823b2aa290ce5e8c6ee042e17c2251deea9f491a149db6fb86f07d8f14bdec
  - Permissions: 600 (owner read/write only)
  - PDF Author metadata: Jacob · YOLO SNIPES
  - Ownership/confidentiality notice: output page 2
- Source PDF SHA-256 (unchanged): f99538f3242bbdb69c1cd5fb64c8778171722eff5013d1fa143d50d628337f10
  - Path: `~/workspace/user/files/SFC_261115_122930_0_pkko.PDF`
- Sample PDF SHA-256: 216edc2f79ea43c6deebc142eb8b2ddd172c0fed6a7a657cfa67a8ed4f212035
  - Path: `~/workspace/your_files/sfc-reformat/SFC-reformatted-sample-first24.pdf`

### Verification summary
- List of Figures: 632 figures mapped; final caption-page mismatch count 0.
- Bookmarks/TOC: 2,423 outline entries after bookmark-noise suppression; printed Contents lists chapters; bookmarks retain section entries except repeated chat-furniture labels suppressed from bookmarks only.
- Low-fill pages by text<350 chars and image area<8%: source 65; output 1 (title page only). Bottom-gap >260 pt body pages: 0 in prior check.
- Extractable word-token coverage: 91.27% (706k/773.5k source tokens). This is not symbol/metric fidelity proof; figure-preserved text does not extract as text.
- Symbol audit (extractable text only): Greek lower 803→186, Greek upper 601→139, operators 1609→105, arrows 141→0, set/logic 42→0. Most missing extractable symbols are inside 1,318 preserved equation figures and chart/table figures; symbol fidelity is therefore figure-preservation-supported in sampled pages, not globally text-verified.
- Numeric audit (extractable text only): numeric token coverage 68.92%; decimals 64.8%; percents 77.9%; thresholds 0.7% extractable (≥ mostly figure-preserved); ranges 79.6%; ratios 56.3%; units 96.6%. Metric fidelity is not claimed from word coverage alone.
- Sampled math/metric pages visually checked: source/output pairs 1→29, 2→29, 3→30, 8→35, 10→37, 1322→1110, 1658→1479, 2552→2259, 2607→2302. Sampled equations/metrics matched visually, including 550%, J = 3.89, 2,926 hours, 78%, and 1:1 on the source p.1658 pair.

### Copies present after final verification
- Source original: `~/workspace/user/files/SFC_261115_122930_0_pkko.PDF`
- Earlier same-name source copy also present: `~/workspace/user/files/SFC_261115_122930_0_667p.pdf`
- Final reformatted PDF: `~/workspace/your_files/sfc-reformat/SFC-PhD-IEEE-reformatted.pdf`
- Sample PDF: `~/workspace/your_files/sfc-reformat/SFC-reformatted-sample-first24.pdf`
- Zero-byte placeholder: `~/workspace/your_files/sfc-reformat/SFC-reformatted-uniform.pdf`
- Intermediates under `~/workspace/your_files/sfc-reformat/`: `content.json`, `figures/` (1,950 PNG crops), `figure-list-pages.json`, `figure-list-pages-finalcheck.json`, `detected-starts.json`, `verification.json`, `symbol-numeric-audit.json`, contact sheets/page renders, build scripts.
- Related records in same folder: `SFC-PROVENANCE-AND-SECRECY-PACKET.md`, `nist-evidence/`, `JACOB-REVIEW-CHECKLIST.md`, `SFC-LEAN-CONVERSION-GUARDRAILS.md`, this log.

### Purge list — do not delete until Jacob confirms
Purge candidates if Jacob confirms: `content.json`; `figures/`; `figure-list-pages.json`; `figure-list-pages-finalcheck.json`; `detected-starts.json`; `verification.json`; `symbol-numeric-audit.json`; `pass1-contact-sheet.jpg`; `final-contact-sheet.jpg`; `symbol-sample-pairs.jpg`; `final-page-*.png`; `SFC-reformatted-sample-first24.pdf`; `SFC-reformatted-uniform.pdf` (0 bytes); build scripts `build_extract.py`, `build_pdf.py`, `build_pdf_uniform_backup.py` if Jacob wants the rebuild path gone.
Keep unless Jacob says otherwise: source PDF(s), final PDF, this handling log, provenance/secrecy packet, NIST evidence copies.

## Final delivery build — 2026-12-15 21:50 CST

- Final PDF: `SFC.pdf` — 1,982 pages, 97,841,598 bytes, Letter, permissions 600.
- SHA-256: `3327664af98f7eb0db5170614899881314980847499a99d4cfbe4ed4885d423c`
- Author metadata: Jacob L. Farmer · YOLO SNIPES. Title: Semantic Field Calculus.
- Visible PDF contains no reformatted/PhD/IEEE process labels, no source-page markers, and no process/fidelity note.
- Verification: List of Figures 629/629 matched; 868 preserved equations; 629 figures; extractable word-token coverage 91.69% (figure-preserved text does not extract as text); low-fill no-image pages only title page and glossary end page.
- Beginning chunk (output pp.25–28) visually verified: equations intact, no clipped equation tops/bottoms, x_i line present, Purpose line single.
- Known limits remain: inline reflowed symbols are symbol-risk (figure-preserved math is symbol-safe); screenshot/chat furniture can reflow as prose; references remain in situ, no fabricated bibliography.
- Intermediates retained pending Jacob's purge decision.
