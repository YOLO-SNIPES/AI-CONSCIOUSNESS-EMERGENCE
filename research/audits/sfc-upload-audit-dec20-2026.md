# SFC Upload Audit — Dec 20, 2026

## Verdict

The uploaded package is **not a reformatted SFC book**. It is a short structural audit shell: a 3-page arXiv-style summary, a 1-page IEEE-style summary, an executive spec, a BibTeX file, and a text-extraction pipeline. It should not replace either standing SFC build.

Useful part: it names third-party/quarantine ranges and flags internal metric conflicts. Unsafe part: the PDFs contain citation/table defects, the package is missing listed source/manifest files, and the pipeline would damage math/figure fidelity if run as a book reformatter.

## Inventory checked

| Uploaded file | Pages / lines | Size | SHA-256 | Read |
|---|---:|---:|---|---|
| `SFC_Reformatted_arXiv_1_7pmb.pdf` | 3 pages | 229,643 bytes | `d8e3ee322ebf32b5e9fb81e00f23e739413f1666fec08bdf75f92b4179fbd82b` | Citations resolved to [1]–[7], but Table 2 has a CCS-weight overlap defect. |
| `Sfc_Master_Arxiv_0_1lfq.pdf` | 3 pages | 274,832 bytes | `ca606442063708fda3f005956edf883031c3773f2bc798fad477119e257f8985` | Draft state: citations show `[?]`, no references section in the compiled PDF, same Table 2 overlap. |
| `Sfc_Ieee_Trans_2_81sq.pdf` | 1 page | 114,490 bytes | `ab6a343c01d1c72a588c2096cf0e28d0579946f0360284573f8edc1a5d836846` | Draft state: citations show `[?]`, Table I CCS-weight row runs off the right edge. |
| `Sfc_Reformatted_Executive_Spec_3_on91.md` | 38 lines | 2.8K | `c83bf4b8e315d35a4b9293427f95249134ba71c129a416624fceb76823154e99` | Spec for a larger package; lists files not included in the upload. |
| `Sfc_Pipeline_Reformatter_4_rb93.py` | 151 lines | 5.1K | `683dfcdcd866443253528f2d6e171f45797e629260e839d003588e2851617cff` | Python compiles; test run completed on a 3-page PDF. Not fidelity-safe for the book. |
| `sfc_references_5_idjn.bib` | 64 lines, 7 entries | 2.9K | `f8f132c4fa578267c3c038c9c1ffae1e3e3e274063ea8f1f17b15efed2705e82` | Decoupled references for NIST IR 8613, YOLO review, statutes/litigation, Sorrosyss, and the SFC manuscript. Legal/factual claims were not independently verified in this check. |

## Staging premise is false in this workspace

The spec and PDFs say the raw 2,302-page PDF is not staged after compaction. In this workspace it is present:

- `SFC-PhD-IEEE-reformatted.pdf`: 2,302 pages, 97,617,764 bytes, SHA-256 `a0b768941cfc029ce235ba5bcfa503e8f4079e03ba78444517c4240b1446eea2`.
- `SFC.pdf`: 1,982 pages, 97,841,598 bytes, SHA-256 `3327664af98f7eb0db5170614899881314980847499a99d4cfbe4ed4885d423c`.
- Source `SFC_261115_122930_0_pkko.PDF`: 2,607 pages, 70,977,573 bytes, SHA-256 `f99538f3242bbdb69c1cd5fb64c8778171722eff5013d1fa143d50d628337f10`.

So the package was built as if the book binary were missing. Here, the book binary is not missing.

## PDF defects found visually

- **Reformatted arXiv, page 2:** Table 2 “CCS Weighting” row overlaps: the long weight string collides with “Lock canonical linear weighting vector.” This is a visible typesetting defect.
- **Master arXiv, pages 2–3:** same Table 2 overlap; citations remain `[?]`; compiled PDF ends with compilation instructions and no references list.
- **IEEE Trans, page 1:** Table I “CCS Weights” Variant B is clipped at the right edge; citations remain `[?]`; the table reference carries a red link box. Not submission-ready.
- **Tone/role:** the PDFs are an audit/peer-read shell. They label SFC constructs “Metaphorical / Undefined,” “Non-operationalized,” “Dimensionally ill-posed,” and “Contradicted by standard inference.” That may be useful as an audit, but it is not a neutral reformatted edition of Jacob L. Farmer’s book.

## Missing package pieces

The executive spec lists these deliverables, but they were not in the upload:

- `sfc_master_arxiv.tex`
- `sfc_ieee_trans.tex`
- `sfc_byte_rigor_manifest.json`

Without the manifest, the pipeline cannot know the quarantine ranges from the spec.

## Pipeline test

Command run on the 3-page Master PDF with a missing manifest path:

- Result: processed 3 pages into 1 shard, 0 quarantined pages, 5,944 extracted UTF-8 bytes.
- Shard SHA-256: `761ccb7d5438c19cbeed3ce6a74c211bd150b1d35523afe82201761174e2ba0d`.

Problems shown by code read + test output:

1. **Fail-open quarantine:** if the manifest is missing, `load_exclusions()` returns `{}`. A missing manifest would include quarantined ranges instead of stopping.
2. **Text-only extraction:** `pypdf` text extraction flattens tables and math. Test output turned `x_i ∈ R^{d_model}` into `xi ∈ Rdmodel`, broke the softmax parentheses, and ran the CCS weights into the next cell as `0.07Lock`.
3. **No figure/equation preservation:** the script does not extract figures, preserve equation images, reconstruct tables, or measure symbol/equation loss.
4. **Not compilable LaTeX:** shards are escaped text fragments with page comments, not a complete LaTeX document with preamble, figures, tables, or bibliography wiring.
5. **Weak verification:** the report hashes input/shards, but does not verify expected page count, expected input hash, chapter range coverage, figure count, equation count, symbol counts, or excluded-range completeness.
6. **Shard budget edge case:** if one page encodes larger than the max shard budget, the output shard can exceed the budget because the script only flushes before adding when the current buffer is non-empty.

## Recommendation

Keep the two standing builds as the real SFC candidates:

- First build: 2,302 pages by pdfinfo, stronger equation preservation in prior audits.
- `SFC.pdf`: 1,982 pages, cleaner presentation in prior work, weaker equation preservation.

Treat this upload as an audit shell and quarantine-spec draft only. Safe next work, if Jacob wants it:

1. Build the missing manifest from the spec ranges and make the pipeline fail closed when the manifest is absent or hash/page checks fail.
2. Add preservation metrics before any full run: page coverage, figure count, equation/symbol counts, table-cell checks, and sample-page visual diffs against the first build.
3. Run only sample ranges first: math-heavy pages, figure pages, table pages, legal pages, and one quarantined range.
4. Fix the short PDFs only if a structural preprint is wanted: resolve citations, repair Table 2/Table I overflow, verify legal and bibliographic claims, and label the document as an audit/spec rather than the book.
