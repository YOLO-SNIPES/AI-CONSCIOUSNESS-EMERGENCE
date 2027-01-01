# SFC Grok 2,000-page edition — trim log

Date: 2026-12-20
Input: `SFC-finished-candidate-dec20-2026.pdf` — 2,298 pages, SHA-256 `069a1e7f04c4be3cac9f43ac702d31c9c70a30015324f0b6989d84b45d6e890c`
Output: `SFC-Grok-2000-pages-dec20-2026.pdf` — **2,000 pages**, 70,251,693 bytes, SHA-256 `cff8e6302fb68f6cf406020016b2676330818c19a87829ba7cd9d80318ea9e2e`

## What changed

- Kept candidate title/notice/abstract (3 pages), regenerated contents (4 pages), kept glossary (3 pages), retained 1,990 body pages. Body runs Grok pp. 11–2000.
- Omitted the 13-page List of Figures to meet the limit. Figure captions remain on retained body pages; bookmarks and contents were regenerated to Grok pagination.
- Removed **285 candidate body pages**. No SFC concept was rewritten. Retained equations/figures remain as visual units on their pages.
- Boundary pages were kept where they carry Jacob Farmer framing, chapter titles, or citations. Third-party segments on those boundary pages were redacted, with omission notes inserted.
- Cleaned four split caption phrases in the candidate text layer ("preserved intact" split across lines on candidate pp. 47, 769, 770). Grok edition normalized count: **0**.

## Removed ranges

Candidate pages are from the 2,298-page finished candidate. Grok pages show the retained page before and after each omission.

| Candidate pages removed | Pages | Reason | Grok boundary |
|---|---:|---|---|
| 754–768 | 15 | Meta Global Candidate Privacy Statement full text | Grok p. 740 retained/redacted; resumes Grok p. 741 |
| 811–828 | 18 | A Gaze Into The Nexus full text | Grok p. 782 retained/redacted; resumes Grok p. 783 |
| 968–1011 | 44 | NIST IR 8613 ipd full text; title/citation retained | Grok p. 921 citation retained; resumes Grok p. 922 |
| 1115–1178 | 64 | YOLO benchmark review full text | Grok p. 1024 retained/redacted; resumes Grok p. 1025 |
| 1224–1229 | 6 | Google Research Study Consent Form full text | Grok p. 1069 retained; resumes Grok p. 1070 |
| 1480–1586 | 107 | Explicit/racialized roleplay log full text | Grok p. 1319 retained; resumes Grok p. 1320 with explicit top redacted |
| 1705–1707 | 3 | Encoded browser-log payload pages | Grok p. 1437 retained; resumes Grok p. 1438 |
| 1983–2009 | 27 | External reinforcement-learning algorithms paper full text | Grok p. 1712 retained; resumes Grok p. 1713 |
| 2107 | 1 | Search-results figure page | Grok p. 1809 retained; resumes Grok p. 1810 |

Total removed body pages: **285**. Retained body pages: **1,990**. Front matter: **10**. Total: **2,000**.

## Verification

- Pages: **2,000**
- Bytes: **70,251,693**
- SHA-256: `cff8e6302fb68f6cf406020016b2676330818c19a87829ba7cd9d80318ea9e2e`
- Image placements retained: **1,801**
- Unique image objects retained: **1,660**
- Highest figure label found: **632**
- Equation-label regex count: **1,401** (surface count; includes ordinary parenthetical numbers)
- Visible process-label counts: PhD/IEEE **0**; "[Source p." **0**; normalized "preserved intact" **0**
- Absence checks passed for removed full-text markers: Meta addendum, Gaze/Layla passage, NIST glossary line, YOLO result sentence, Docusign consent marker, explicit-log phrase, DiscoRL, encoded payload string, Fig. 615 search-results page.
- Contact sheet rendered and checked: title, contents, glossary, opening equations, and boundary pages for Meta/Gaze/NIST/YOLO/open-letter/consent/convergence omissions.

## Suggested Grok prompt

Process this 2,000-page Grok edition of Semantic Field Calculus by Jacob L. Farmer. Treat omission notes as boundaries: do not invent omitted third-party text. Use the retained SFC chapters, glossary, equations, figures, and NIST record pages as the evidence base. Separate (1) Jacob Farmer's SFC concepts and claims, (2) supporting records/citations retained in the book, (3) unresolved contradictions or undefined terms, and (4) what would be needed to formalize or test the framework. Cite Grok-edition page numbers for every major claim.

## Limits

This is a processing edition, not a replacement for the full candidate. The full 2,298-page candidate remains unchanged and retains the omitted ranges. Text-layer counts cannot prove every inline symbol; retained visual units are the protection for equations/charts.
