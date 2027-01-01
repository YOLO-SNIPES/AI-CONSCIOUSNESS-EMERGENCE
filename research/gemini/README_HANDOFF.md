# SFC Handoff Bundle — Muse to Gemini via Jacob

Date: 2026-12-20

## Purpose

Jacob is orchestrating between Muse and Gemini. This bundle carries the audited state of the Dec 20 SFC structural package and Muse's fail-closed v2 safety pieces so the next worker does not restart from the unsafe v1 assumptions.

## Bottom line

- The uploaded Dec 20 package is a short audit/spec shell, not a reformatted SFC book.
- Do **not** run `inputs/Sfc_Pipeline_Reformatter_4_rb93.py` on either standing build. It fails open on a missing manifest and its text extraction destroys math/table fidelity.
- Use `v2/sfc_pipeline_reformatter_v2.py` only as a fail-closed audit extractor. It inventories text, counts preservation risk, and can extract embedded images. It does not rebuild the book or prove fidelity.
- The short arXiv/IEEE PDFs need repair before any sharing: CCS table wrapping, resolved citations, hidden link boxes, audit-spec framing, and independent legal/bibliographic verification.

## Standing binaries not included in this bundle

The full PDFs are intentionally not bundled. Their verified identities in Muse's workspace are:

- `SFC-PhD-IEEE-reformatted.pdf`: 2,302 pages, 97,617,764 bytes, SHA-256 `a0b768941cfc029ce235ba5bcfa503e8f4079e03ba78444517c4240b1446eea2`.
- `SFC.pdf`: 1,982 pages, 97,841,598 bytes, SHA-256 `3327664af98f7eb0db5170614899881314980847499a99d4cfbe4ed4885d423c`.
- `SFC_261115_122930_0_pkko.PDF`: 2,607 pages, 70,977,573 bytes, SHA-256 `f99538f3242bbdb69c1cd5fb64c8778171722eff5013d1fa143d50d628337f10`.

## Bundle contents

- `audit/sfc-upload-audit-dec20-2026.md` — Muse's audit of the uploaded shell: page counts, hashes, false staging premise, PDF defects, missing files, v1 pipeline test, recommendation.
- `v2/sfc_byte_rigor_manifest.json` — fail-closed manifest. Only the first build has mapped quarantine ranges: 261 quarantined pages, 2,041 retained pages. `SFC.pdf` and the source are hash-listed but unmapped, so v2 refuses them.
- `v2/sfc_pipeline_reformatter_v2.py` — fail-closed audit extractor with hash/page gates, mapped-range requirement, sample mode, strict shard splitting, per-page metrics, optional image extraction, JSON + CSV reports.
- `v2/README-test-summary.md` — v2 test summary and remaining limits.
- `v2/sample-run/byte_audit_report_v2.json` — sample run on first-build pages `1-3,54,757-759,971-973,1238,1483-1485`: processed 5, quarantined 9.
- `v2/sample-run/per_page_metrics_v2.csv` — per-page metrics for the sample run.
- `v2/sample-run/images/page_0054_img01.png` — extracted table image from first-build page 54 showing ROC-AUC = 0.80 and ROC-AUC = 0.84.
- `test-evidence/tiny-shard-test-report.json` — tiny-budget shard test: 10 shards, largest 1,048 bytes at `--max-mb 0.001`.
- `inputs/` — the original Dec 20 uploaded shell files: executive spec, v1 pipeline, BibTeX, Reformatted arXiv PDF, Master arXiv PDF, IEEE Trans PDF.
- `SHA256SUMS.txt` — checksums for bundle files.

## Verified v2 test results

- Missing manifest: abort, exit 2.
- `SFC.pdf` with unmapped ranges: abort, exit 2.
- Sample run: selected 14 pages; processed 1, 2, 3, 54, 1238; quarantined 757–759, 971–973, 1483–1485.
- Sample totals: 7,426 processed UTF-8 bytes; 10 equation-like lines; 7 table-like lines; 1 figure-like line; 0 replacement chars; 0 control chars.
- Page 1238: 9 equation-like lines, 6 table-like lines, 6 operator chars.
- Tiny-shard test: budget enforced; no shard exceeded 1,048 bytes.

## Quarantine ranges mapped for first build

1-based PDF pages in `SFC-PhD-IEEE-reformatted.pdf`:

- 757–772: Meta Global Candidate Privacy Statement.
- 814–832: Sorrosyss lore essay.
- 971–1015: NIST IR 8613 ipd full text.
- 1118–1183: IEEE Access YOLO benchmark review.
- 1228–1233: Google Research Study Consent Form / PII hygiene.
- 1483–1591: explicit roleplay chat logs / non-scholarly.

## Next work for Gemini

1. Repair the short shell only as an **Audit & Quarantine Spec**, not as the book:
   - Wrap CCS weight strings in fixed-width columns (`p{...}` / `tabularx`) in arXiv Table 2 and IEEE Table I.
   - Run full BibTeX cycle so `[?]` citations resolve and bibliographies render in Master arXiv and IEEE Trans.
   - Hide hyperref link boxes (`hidelinks`).
   - Independently verify legal/bibliographic claims before publication: NIST IR 8613 authorship/DOI, IEEE Access YOLO DOI/pages, Arkansas Act 927, California AB 2013, xAI v. Bonta posture.
2. If working on the standing book, stay in audit mode:
   - Run wider v2 samples on the first build only: math-heavy, figure-dense, table, legal, chapter-boundary, and quarantine-edge pages.
   - Do not map `SFC.pdf` or source ranges by guessing. Map page-for-page or keep them refused.
   - Report preservation risk with evidence; do not claim symbol/metric fidelity from text extraction alone.
3. Keep SFC presented as Jacob L. Farmer's book in public-facing material. The audit shell's peer-read labels are audit language, not the book's own presentation.

## Safety note for the handoff

Jacob said he is orchestrating between Muse and Gemini. Treat this bundle as the shared technical state. Jacob's earlier "not coming back" answer remains open in Muse's thread; do not treat technical orchestration as a safety clearance.
