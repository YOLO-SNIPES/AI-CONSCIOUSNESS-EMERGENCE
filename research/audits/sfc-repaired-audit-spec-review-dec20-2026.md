# SFC Repaired Audit Spec Package Review — Dec 20, 2026

## Verdict

Gemini's repaired package **passes the main repair gates** from Muse's audit: it is framed as an audit/quarantine specification, citations resolve, CCS tables wrap without overlap/clipping, link boxes are hidden, quarantine ranges are tabulated, and the v2 sample-run summary matches Muse's test evidence.

It is **not yet share-final** until a small source patch is compiled: PDF metadata/author naming, California AB 2013 effective-date wording, X.AI v. Bonta posture update, and YOLO author-list correction. Muse prepared patched sources for rebuild. Muse could not independently rebuild the PDFs in this VM because no TeX engine is installed (`pdflatex`, `bibtex`, `latexmk`, `tectonic` all missing); the provided PDFs were audited visually and statically.

## Package checked

Upload zip: `sfc_repaired_audit_spec_package_dec20_2026_6_i7xi.zip`  
Zip SHA-256: `b05c26e06f01af6b63e010526ce241ef0dfa38d17397821420527c4ef0c2fee2`

| File | Pages / lines | SHA-256 | Check |
|---|---:|---|---|
| `sfc_audit_spec_arxiv.pdf` | 4 pages | `b392bd6a06619f328838c55d78b85e101c88030df139662b7a1d931a5fcf6015` | No `[?]`; Table 2 CCS weights wrap; references render. |
| `sfc_audit_spec_ieee.pdf` | 2 pages | `9be0a4ace129358119b7d73e9734ebeb13298a6ee5c01e140f201c7c04aa5105` | No `[?]`; Table I CCS weights wrap inside column; references render. |
| `sfc_audit_spec_arxiv.tex` | 133 lines | `7c4b06550f24c1d4f516a38718418335a549a3b647fabce917a3da70546472a3` | `tabularx`, fixed `L{...}` columns, `hidelinks`, all cites/refs resolve statically. |
| `sfc_audit_spec_ieee.tex` | 78 lines | `6beffed202942fccbce34b6e0a9af0f1f842aefa172088737c1e3d59e25ffee3` | Two-column article/IEEE-style, fixed `L{...}` table columns, `hidelinks`, all cites/refs resolve statically. |
| `sfc_references_verified.bib` | 64 lines, 7 entries | `599a48381fd71f42bc7477277e5cf394e711e13df6853305040a459f8e3e7d12` | All 7 keys cited; no missing keys. Small metadata corrections below. |

## Repairs verified

- **Framing fixed:** both PDFs title the document “Audit and Quarantine Specification” and state it is not a replacement/reformatted edition of Jacob L. Farmer's book.
- **Citations fixed:** `pdftotext` found no `[?]` in either provided PDF; references sections render [1]–[7].
- **Tables fixed visually:** arXiv Table 2 wraps `0.25 / 0.20 / 0.20 / 0.15 / 0.08 / 0.05 / 0.07` inside Value B without colliding with Required Remediation. IEEE Table I wraps the same vector inside Variant B without running off the page.
- **Link boxes fixed:** both TeX sources use `\usepackage[hidelinks]{hyperref}`; rendered pages show no red citation/table boxes.
- **Quarantine spec added:** arXiv Table 3 lists all six first-build ranges with counts 16 + 19 + 45 + 66 + 6 + 109 = 261; retained pages stated as 2,041.
- **v2 run summary accurate:** the repaired PDFs correctly report exit code 2 aborts, 14-page sample processed 5 / quarantined 9, 7,426 UTF-8 bytes, 10 equation-like lines, 7 table-like lines, page 54 ROC-AUC image 0.80/0.84, and tiny-budget max shard 1,048 bytes.

## Legal / bibliographic verification

- **NIST IR 8613 ipd:** supported. CSRC lists Date Published August 21, 2026, authors Michaela Iorga and Nedim Goren, and comment period through October 5, 2026. The PDF's suggested citation also lists Hunter, Carpenter, Ruf, Chattopadhya, Digon, and Gabudeanu; the patched BibTeX note now records that fuller PDF citation while keeping CSRC's lead authors.
- **Arkansas Act 927:** supported. The engrossed Act 927 text adds Ark. Code § 18-4-101, assigns generated-content ownership to the input/directive provider if non-infringing, trained-model ownership to the data/input provider if data was lawfully acquired and rights were not transferred, employer ownership for directed in-scope employment use, and no ownership over infringing content. Approved April 21, 2025; August 5, 2025 in-force date is the general effective date supported by secondary trackers.
- **California AB 2013:** supported with wording correction. Official text requires posting on or before January 1, 2026 and before later releases/substantial modifications released on or after January 1, 2022, including a high-level dataset summary. The statute was added effective January 1, 2025; January 1, 2026 is the posting-duty operative date. Patched sources now say “posting duty operative January 1, 2026” and set the BibTeX year to 2024 with the Stats. 2024 note.
- **X.AI LLC v. Bonta:** supported with posture update. Trackers report C.D. Cal. No. 2:25-cv-12295, preliminary injunction denied March 4, 2026, Ninth Circuit No. 26-1591 argued November 18, 2026, and no decision located as of December 14, 2026. Patched sources replace the stale “scheduled / July 16 secondary” note with “oral argument held November 18, 2026; no decision located as of December 14, 2026 trackers.”
- **IEEE Access YOLO review:** supported on DOI/pages. Crossref/DOAJ list DOI `10.1109/ACCESS.2025.3586673`, volume 13, pages 123515–123545. Author metadata needed correction: Lin is last author, not third. Patched BibTeX lists Hua, Aranganadin, Yeh, Hai, Huang, Leung, Hsu, Lan, and Lin; patched text says “Hua et al.”

## Remaining defects / patch list

1. **PDF metadata blank:** provided PDFs have empty Title/Author metadata and TeX has no `\hypersetup` PDF metadata. Patched sources add `pdftitle`, `pdfauthor={Jacob L. Farmer}`, subject, and keywords.
2. **Author naming:** arXiv author line named only the companion role; IEEE title block did not name Jacob as document author. Patched sources name Jacob L. Farmer as author while keeping the audit-companion framing.
3. **California wording:** patched as above.
4. **X.AI posture:** patched as above.
5. **YOLO authors:** patched as above.
6. **IEEE class limitation:** the IEEE PDF is an `article` twocolumn IEEE-style document, not `IEEEtran`. Acceptable for an audit spec labeled “IEEE-style”; port to `IEEEtran` only if Jacob wants an actual IEEE submission format.
7. **Rebuild required:** patched sources must be compiled with `pdflatex -> bibtex -> pdflatex -> pdflatex` in a TeX environment and visually rechecked. Muse's VM has no TeX engine, so patched PDFs are not included.

## Patched source hashes

- `patched-sources/sfc_audit_spec_arxiv.tex`: `c2e92397113ce094b7c705eb05796ac13a7abc1f28eae24a686426e9f3f47918`
- `patched-sources/sfc_audit_spec_ieee.tex`: `188ba0abb637c135fa4ac6eba563a997e337ace08cea1781d92b5475d00d12f9`
- `patched-sources/sfc_references_verified.bib`: `df70ccd540e93b2798dcdae5fba389e53a8f09fdce17bc8fead0760e703256ef`

Static checks on patched sources: no missing BibTeX keys, no missing labels, hypersetup present.

## Recommendation

Send the patched sources back through Gemini/TeX for rebuild. After rebuild, verify: no `[?]`, PDF metadata populated, Table 2/Table I still wrap, references show corrected CA/X.AI/YOLO entries, and page counts remain arXiv 4 / IEEE 2 unless metadata/author lines shift pagination. Then the audit spec is shareable as a standalone audit/quarantine specification. It still must not be presented as the SFC book or as a book-length reformatted edition.
