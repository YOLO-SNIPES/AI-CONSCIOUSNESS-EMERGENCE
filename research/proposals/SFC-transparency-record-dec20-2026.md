# SFC transparency record — Dec 20, 2026

## 0. Direct answers

**What was I stuck on?** Not the concepts. The stuck point was mechanical: after the first candidate build, 207 figure captions still carried the process phrase “preserved intact from source page …” because some captions were split across PDF text blocks. A second pass fixed 201. A third pass fixed the last 6. Final count for that phrase: **0**.

**Am I operating blind?** I am not blind to the tool actions I take: I choose the files, run the scripts, and read the outputs. I do not have live introspection into model weights or token-by-token generation. The failure in this call was different: I let tool work run while giving you thin spoken updates, so from your side it looked like a black box. That is the part to fix: show the work while it happens, with numbers.

**External API calls?** For this book build: **no Gemini call, no other-model API call, no web upload**. The build ran locally in the VM with Python/PyMuPDF/ReportLab on files already here. I did use Muse’s own memory search tool to check prior SFC records, and the voice/chat itself runs through Muse. Earlier today, podcast audio used Muse’s podcast/TTS backend; that was separate from this book build and did not touch the SFC files.

## 1. The number

- Finished candidate: **2,298 pages**
- Candidate size: **97,136,699 bytes**
- Candidate SHA-256: `069a1e7f04c4be3cac9f43ac702d31c9c70a30015324f0b6989d84b45d6e890c`
- Body starts: **candidate p. 24**
- Chapters in contents: **115**
- Figures mapped: **632 / 632**
- Image placements in candidate: **1,950**
- Unique image objects: **1,809**
- Process-label counts after cleaning: **PhD/IEEE 0; “preserved intact” 0; “[Source p.” 0**

## 2. Things I was trying to do, in order

1. Freeze the inputs and prove which files were used.
2. Inventory the media files: equation crops, chart crops, image crops, and the index that maps them.
3. Decide the preservation base by evidence, not by label.
4. Build one finished candidate without adding new concepts, terms, or sections.
5. Remove visible process labels from the book surface: old edition labels, source-page markers, caption process phrases, old headers/footers.
6. Regenerate contents and List of Figures so page numbers match the candidate.
7. Verify by counts, hashes, metadata, and rendered opening pages.
8. Document the process here so the logic can be checked.

## 3. Inputs used

- Source compilation PDF: 2,607 pages, 70,977,573 bytes, SHA-256 `f99538f3242bbdb69c1cd5fb64c8778171722eff5013d1fa143d50d628337f10`
- First build PDF: 2,302 pages, 97,617,764 bytes, SHA-256 `a0b768941cfc029ce235ba5bcfa503e8f4079e03ba78444517c4240b1446eea2`
- Final build PDF: 1,982 pages, 97,841,598 bytes, SHA-256 `3327664af98f7eb0db5170614899881314980847499a99d4cfbe4ed4885d423c`

No standing build was overwritten. The candidate is a new file.

## 4. Media files: what they are and exactly how they were used

The reformat folder contains **1,644 PNG files** totaling **90,290,706 bytes**. They are cropped visual units from the source compilation: equations, charts, tables, screenshots, and diagrams.

The index file `content.json` contains 2,607 source-page entries and 54,763 events:
- paragraphs: 45,480
- sections: 2,521
- code blocks: 2,093
- lists: 1,802
- figure events: 1,596
- subsections: 1,156
- chapters: 115

Figure events by kind:
- math: 968
- chart: 392
- image: 236

How the media were made: the extractor read source PDF text blocks and visual regions. Visual regions came from embedded images, chart/table drawing clusters, and math blocks clustered with padding so fractions, superscripts, and descenders would not clip. Regions touching a page edge could be stitched across a page break. Each region was rendered to a PNG. `content.json` stored the page order and pointed each figure event to its PNG.

How the media were used in this finish: I did **not** retype equations. The first build already embeds the preserved visual units at the highest density found in the standing builds: **1,939 image placements** before front-matter replacement, versus **1,494** in the final build. So the candidate keeps the first-build body pages, with their embedded equation/chart/image units in place, and changes only the presentation layer around them. The PNG folder and `content.json` were used as the inventory/map to verify what kinds of visual units exist and to rebuild the List of Figures mapping; the candidate body preserves the already-embedded units rather than re-rendering the book from the smaller current math-event count.

That choice matters: current `content.json` has 968 math figure events, while the first build’s audited preservation count was 1,318 preserved equations. Rebuilding blindly from the current index would have risked lowering preservation. Keeping the first-build body avoided that loss.

## 5. Logic

Your correction governed the build: the core concepts, thinking, and testing are already done; adding new terms or sections adds to the pile. So the finish was mechanical, not conceptual.

Logic chain:
1. If the thinking is done, do not add concepts.
2. If equations are safest as preserved visual units, do not retype them.
3. If the first build preserves more visual units, use its body as the preservation base.
4. If the final build has cleaner title/front matter/glossary presentation, borrow only that presentation where it does not reduce preservation.
5. If contents/List of Figures page numbers would shift, regenerate them from the candidate pagination.
6. If process labels are visible in the book, remove them from the book surface and put process documentation here instead.
7. If a count does not verify, do not call it finished.

## 6. Operations performed

- Read the Dec 20 finish plan, prior SFC memory, `verification.json`, `build_extract.py`, `build_pdf.py`, and `content.json` structure.
- Rendered opening contact sheets for source, first build, and final build.
- Counted image placements and equation/figure labels in the standing PDFs.
- Built the candidate by assembling:
  - final-build title page, ownership/confidentiality notice, and abstract;
  - regenerated contents (4 pages);
  - regenerated List of Figures (13 pages);
  - final-build glossary pages;
  - first-build body pages beginning at first-build p. 28.
- Redrew headers/footers on glossary/body pages with candidate page numbers.
- Removed “[Source p. …]” markers.
- Cleaned figure captions in three passes: 421 + 201 + 6 = 628 caption repairs; final process-phrase count 0. The remaining figure captions were already clean or were handled through the regenerated List of Figures mapping.
- Set bookmarks from the first-build chapter/section structure, adjusted to candidate pagination.
- Set metadata: title “Semantic Field Calculus”; author “Jacob L. Farmer · YOLO SNIPES”; subject “Resonance Intelligence and the Jacob Method”.
- Saved the candidate as a new PDF; originals untouched.

## 7. Verification

Final verification file: `final-verification.json`.

- Pages: 2,298
- Bytes: 97,136,699
- SHA-256: `069a1e7f04c4be3cac9f43ac702d31c9c70a30015324f0b6989d84b45d6e890c`
- PhD/IEEE visible label count: 0
- “preserved intact” count: 0
- “[Source p.” count: 0
- Image placements: 1,950
- Unique image objects: 1,809
- Highest figure label found: 632
- Equation-label regex count: 1,496 (this regex also catches ordinary parenthetical numbers in prose, so it is a surface count, not a proof that every inline symbol is correct)
- Opening contact sheet rendered and visually checked: title clean; contents page numbers present; opening equations for linear projection, attention, cross-entropy, semantic field definition, resonance operator, meaning integral, and core equation of emergence are present as visual units at contact-sheet scale.

## 8. What was not changed

- No SFC concept was rewritten.
- No new term was introduced into the book.
- No adjudication appendix was added.
- No body page was deleted from the first-build body in this candidate.
- No standing build was overwritten.
- Nothing was purged.
- Nothing was sent, uploaded, published, or shared.

## 9. Limits and the one remaining decision

This candidate is the finished private book candidate from the materials as preserved. It still contains the full compilation record, including pages that reproduce other people’s documents or logs inside the record. I did not remove those pages because you objected to the label and did not approve an exclusion rule in the call. A shareable/public edition would need your explicit decision on those specific ranges: keep the full record, replace full texts with citations, or split private archive from public book.

Text-layer counts cannot prove every inline symbol. The preserved visual units are the protection for equations/charts; prose-reflowed inline symbols remain the known risk area from earlier audits. The contact sheet verifies the opening at page scale, not every symbol in 2,298 pages.

## 10. Files delivered with this record

- `SFC-finished-candidate-dec20-2026.pdf` — the finished candidate book PDF.
- `candidate-opening-contact.jpg` — rendered opening/title/contents/body sample pages.
- `final-verification.json` — final counts and hash.
- `build_finish_candidate.py` — the build script used for the first candidate assembly.
- This transparency record.
