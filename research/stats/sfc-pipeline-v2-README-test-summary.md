# SFC Pipeline v2 — Generated First

Choice made: manifest + fail-closed pipeline first. The repaired arXiv/IEEE shell is cosmetic until the standing-book safety gates exist.

## Files generated

- `sfc_byte_rigor_manifest.json` — SHA-256 `8f68859df0fca2930fcdb2714b284ce6aede9dec08d08033094e3fd5b4f99332`
- `sfc_pipeline_reformatter_v2.py` — SHA-256 `98021ab6e9e278a739b1cc1ff77f011e0d837c5f7beb125c01caa7a741c2e6d3`
- `sample-run/byte_audit_report_v2.json` — SHA-256 `016a5e43728e24150f9fb9cc4b42b5c8e17f2d4930e8929fa8257698d08131f8`
- `sample-run/per_page_metrics_v2.csv` — SHA-256 `04915de4c32f4c5eca71fee5968d98f6f4eb20c9150ae54349e022a2c0fd6610`
- `sample-run/images/page_0054_img01.png` — SHA-256 `9998b2c3a85f03b2b93f7c7ff4b7986a1bd051e76c3a1d11a30eb18467ec2664`

## Manifest decisions

- First build (`SFC-PhD-IEEE-reformatted.pdf`) is the only input with mapped quarantine ranges: 2,302 pages, 97,617,764 bytes, SHA-256 `a0b768941cfc029ce235ba5bcfa503e8f4079e03ba78444517c4240b1446eea2`.
- Quarantined/excluded first-build ranges total 261 pages; retained pages total 2,041.
- `SFC.pdf` and the 2,607-page source are hash-listed but marked `ranges_status: unmapped`. The v2 pipeline refuses them until ranges are mapped page-for-page.

## Fail-closed gates in v2

- Missing/invalid manifest: abort.
- Input SHA-256, byte size, or page-count mismatch: abort.
- Unmapped quarantine ranges: abort.
- Out-of-bounds or overlapping quarantine ranges: abort.
- Full-book run without sample pages or explicit text-inventory acknowledgement: abort.
- Shard budget: oversized page blocks are split; no shard may exceed the byte budget.

## Tests run in this workspace

The three binaries are readable here by `pdfinfo`/hash checks, so the sample tests ran against the actual first build.

1. **Missing manifest negative test:** exit 2, `FAIL-CLOSED: manifest not found`.
2. **Unmapped input negative test:** `SFC.pdf` exit 2, `FAIL-CLOSED: quarantine ranges are not mapped for input sfc_pdf_1982`.
3. **Sample run:** pages `1-3,54,757-759,971-973,1238,1483-1485` with image extraction.
   - Selected 14 pages; processed 5; quarantined selected 9.
   - Quarantined correctly: 757–759 Meta privacy range, 971–973 NIST IR 8613 range, 1483–1485 explicit-log range.
   - Processed pages: 1, 2, 3, 54, 1238.
   - Totals: 7,426 processed UTF-8 bytes; 10 equation-like lines; 7 table-like lines; 1 figure-like line; 0 replacement chars; 0 control chars.
   - Page 54 produced one extracted image: a table image showing ROC-AUC = 0.80 and ROC-AUC = 0.84. This is exactly the kind of asset a text-only shard would flatten or lose.
   - Page 1238 metrics: 9 equation-like lines, 6 table-like lines, 6 operator chars.
4. **Tiny-shard budget test:** pages `1-3,54,1238` at `--max-mb 0.001` produced 10 shards; largest shard was 1,048 bytes, matching the enforced budget.

## Limits that remain

- v2 is an audit extractor, not a book reformatter. It inventories text, counts symbols/equation-like/table-like lines, and can extract embedded images. It does not reconstruct layout, captions, table geometry, equation rendering, or bibliography wiring.
- Symbol/equation metrics are heuristics. They can flag risk; they cannot prove fidelity.
- Before any full retained-page inventory, sample more ranges: math-heavy pages, figure-dense pages, table pages, legal pages, chapter boundaries, and pages adjacent to quarantine edges.
- Before any repaired preprint shell is shared, fix CCS table wrapping, resolve citations with a full BibTeX pass, hide link boxes, retitle it as an audit/quarantine spec, and independently verify legal/bibliographic claims.

## Suggested next step

Run a wider sample audit on the first build only, then decide whether the short arXiv/IEEE shell is worth repairing as a separate audit preprint. Do not run the old v1 pipeline on either standing build.
