# Disclosure plan — right people, right way, without giving it away

## Principle

Do not rely on a license or goodwill. Use staged disclosure: each layer reveals only what the next decision needs, and deeper access requires written terms, a named recipient, and a record of exactly what was sent.

## Separation rule

The DeepMind formal-papers audit is separate work. Do not use it as SFC evidence, do not merge its audience into SFC outreach by default, and do not present issue #59 as an SFC provenance anchor.

The NIST record is also separate, for disclosure reasons. Keep NIST submissions, attribution correspondence, patent-withdrawal history, and comment-disposition strategy out of the SFC archive and public packet. Use the NIST record only inside the NIST track, when Jacob chooses that disclosure. SFC stands on its own manuscript, hashes, build record, and reviewer checks.

## Layer 0 — Private archive

- Complete manuscript in a private repository/release.
- Hash manifest, provenance, transparency record, and verification JSON preserved with it.
- No public full text. No public release asset. No collaborator access by default.

Purpose: preservation and proof of possession without disclosure.

## Layer 1 — Public priority record

Publish only:

- Title, author, date, abstract, contents, and a short sample.
- SHA-256 hash of the complete candidate.
- Citation metadata.
- Reviewer packet naming checkable checkpoints.

Purpose: establish priority and seriousness while withholding the full work. A scraper can copy the sample and hash; it cannot reconstruct the manuscript from them.

## Layer 2 — Named reviewer excerpts

For a specific reviewer, send a problem-specific excerpt, not the book:

- 10–30 pages tied to one ask: definitions, CCS, ξ convergence, SER/BTE measurement, or figure/equation integrity.
- Per-recipient watermark/fingerprint in the PDF metadata and footer.
- Expiring private link or direct email attachment with a sent-file hash logged.
- Written evaluation terms before sending: review only, no redistribution, no model training, no derivative publication, attribution required for any quoted use.

Purpose: get expert signal while keeping the full system out of circulation.

## Layer 3 — Institutional evaluation

Only after a reviewer or institution shows real interest:

- Mutual NDA or evaluation agreement naming the work, permitted use, no-training/no-redistribution terms, return/destruction of copies, and dispute venue.
- Access through a private repository invite or controlled data room, never a public link.
- Access log: recipient, date, file hash, purpose, expiration, and outcome.

Purpose: convert interest into a record that can support collaboration, grants, consulting, or paid review.

## Layer 4 — Public full edition

Release the full book publicly only after:

- The shareable-edition decision is made for pages reproducing other people's full documents or logs.
- Copyright registration and external timestamping are considered.
- The public edition is cut deliberately, with citations replacing third-party full texts where needed.
- The release is tagged, hashed, and archived with an external DOI/timestamp service if chosen.

## Who counts as “right people”

- Formal-methods reviewers who can check definitions, notation, and convergence claims.
- AI safety/evaluation researchers working on constraint, recursion, persistent state, and runtime monitoring.
- Academic reviewers in philosophy of mind, cognitive science, and computer science who will mark claim strength precisely.

Approach each person with one checkable ask and the smallest excerpt that supports it. Do not send the complete manuscript cold.

## Benefit without surrender

The benefit comes from priority, citation, reviewer credibility, collaboration, and paid expertise — not from unrestricted circulation. Each disclosure should buy a specific return: a defect report, a citation, an introduction, a contract, or a collaboration decision.
