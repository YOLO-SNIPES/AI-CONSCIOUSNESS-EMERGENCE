# Release checklist

## Recommended split

- **Public repository:** README, CITATION.cff, LICENSE.txt, SHA256SUMS.txt, PROVENANCE.md, REVIEWER-PACKET.md, public sample PDF, release notes.
- **Private archive:** complete candidate PDF, source compilation, standing builds, build scripts, verification JSON, transparency record, processing editions.
- **Optional public full edition:** only after the author decides how to handle pages reproducing other people's full documents or logs.

## Repository settings

- Repository name: `semantic-field-calculus` or `SFC` under YOLO-SNIPES.
- Description: "Semantic Field Calculus by Jacob L. Farmer — public priority record, sample, citation, and hash manifest."
- Topics: semantic-field-calculus, resonance-intelligence, ai-consciousness, formal-methods, constraint-systems, jacob-method.
- Default branch: `main`.
- Branch protection: require pull requests for changes to README, CITATION.cff, LICENSE.txt, SHA256SUMS.txt, and PROVENANCE.md; block force pushes; require conversation resolution.
- Issues: enable with templates for definition defect, formalization checkpoint, evidence question, and figure/equation defect.
- Discussions: optional; enable only if the author wants public conversation separate from defect reports.
- Wiki/projects: disable unless actively used.
- Releases: create tag `v2026.12.20` with the public sample and SHA256SUMS.txt attached. Attach the complete candidate only to a private release or private repository.
- Large files: use Git LFS or release assets for PDFs over normal Git limits. Do not commit the 102.7 MiB Grok zip to normal Git history.
- Signing: publish SHA-256 hashes in the repo and release notes. Add signed tags/commits only with an author-controlled signing key; do not fake a signature with a hash alone.
- Timestamp strength: GitHub release time plus hash manifest is the first layer. For stronger external timestamping, archive the public release with Zenodo or OSF and add the DOI/URL back to CITATION.cff and PROVENANCE.md.

## Outreach after the record is live

Do not mass-send the manuscript. Send the public record link and reviewer packet to named reviewers or institutions already connected to the work, with one specific ask per recipient. Keep private full-text access invite-only until the shareable-edition decision is made.
