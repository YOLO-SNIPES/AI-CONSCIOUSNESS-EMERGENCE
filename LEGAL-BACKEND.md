# Legal Backend Roadmap — Independent Researcher

For Jacob L. Farmer and the AI-CONSCIOUSNESS-EMERGENCE archive.
Researched 2027-01-01 from current public sources, cited below.
This is general information, not legal or tax advice. Costs and
timelines are labeled as reported by their sources and change;
verify before filing or signing anything.

## The short order of operations

1. Free identity layer: ORCID iD, CITATION.cff (already in repo),
   Zenodo DOI on next release.
2. Cheap protection layer: copyright registration of the core book
   ($45–$85), trademark only if a name will be used in commerce
   ($350/class).
3. Money layer: W-9 readiness, EIN instead of SSN on forms,
   fiscal sponsor or entity only when money is actually coming.
4. Institutional layer: mutual NDA before confidential exchange,
   CRADA through a lab's technology transfer office, SAM.gov/UEI
   only for federal awards as an entity.

## 1. Copyright registration

Copyright exists automatically when original work is fixed; it does
not cover ideas, methods, or systems themselves. Registration with
the U.S. Copyright Office creates a public record, is generally
required before suing over a U.S. work, and registering before
infringement or within three months of publication preserves
statutory damages and attorney's fees.

- Cost (reported Dec 2026): Single Application $45, Standard $65,
  rising to $55 / $85 on 2027-01-05. A work containing material by
  others, or AI-generated text to exclude, uses the Standard
  Application.
- Timeline (reported): online claims with uploaded deposit averaged
  3.4 months with no examiner questions (Apr–Sep 2026 closures);
  effective date is the day the Office receives complete
  application, fee, and deposit.
- Practical move: register the core SFC book/manuscript as one work;
  the repo's commit history and hashes already support priority,
  registration strengthens remedies.

## 2. DOI / Zenodo

Zenodo (CERN) archives GitHub releases and mints DataCite DOIs free.
Connect GitHub in Zenodo settings, switch the public repo on before
publishing a formal GitHub Release; Zenodo snapshots it and issues a
Concept DOI (latest version) and a Version DOI (exact release).
CITATION.cff or .zenodo.json in repo root controls metadata.
A DOI proves a citable snapshot exists; it does not prove review,
correctness, or endorsement. Requires Jacob's own Zenodo/GitHub
account action; cannot be done by an agent.

## 3. ORCID

Free, no institutional affiliation required, minutes to register.
A persistent identifier distinguishing Jacob L. Farmer's outputs
across publishers, funders, and name forms. Add the iD to
CITATION.cff, Zenodo profile, and manuscripts once created.
Requires Jacob's own registration; never pay a site for an ORCID iD.

## 4. Trademark — SFC / Jacob Method

Trademark protects names used in commerce to identify goods/services,
not ideas or book titles alone. USPTO base fee is $350 per class
(TEAS Plus/Standard ended 2025-01-18), plus $100/class insufficient
information and $200/class free-form description surcharges;
intent-to-use adds $150/class Statement of Use. Reported averages
(Jul–Sep 2026): 4.1 months to first review, 9.5 months to outcome;
maintenance $325/class at years 5–6, $650/class at years 9–10.
Only worth it if "Semantic Field Calculus" or "Jacob Method" will
brand services/products; descriptive names face refusal risk.
Clearance search first; a filing reserves a date, it is not approval.

## 5. Entity options

- Sole proprietor: no state entity filing, no separation between
  personal and business liability, income on personal return
  (Schedule C). Simplest; institutions can still pay an individual.
- Arkansas LLC: $45 online / $50 paper formation (reported Dec
  2026), flat $150 annual franchise tax due May 1, liability
  separation if formalities kept, taxed as disregarded/partnership
  by default. Worth it when contracts, collaborators, or risk grow.
- Nonprofit corporation: $45 online / $50 paper in Arkansas, free
  annual report Aug 1, but tax-exempt status is a separate IRS
  application ($275–$600 reported, months), board/governance
  overhead, and assets locked to charitable purpose. Only if the
  mission and funding genuinely require it; fiscal sponsorship is
  usually the lighter first step.
- EIN: free from IRS, keeps SSN off W-9s and vendor systems;
  recommended before any institutional payment.

## 6. Tax forms institutions require

- Form W-9: given to the payer (not IRS) before first payment;
  legal name, classification, address, TIN (SSN or EIN), signature.
  No W-9 can mean no payment or 24% backup withholding.
- Form 1099-NEC: payer reports nonemployee compensation at/above
  threshold — $2,000 for 2026 payments, $2,100 for 2027 (reported,
  Rev. Proc. 2026-35) — due Jan 31. Income is taxable and
  reportable with or without the form. Grants, prizes, and royalties
  have their own reporting (1099-MISC categories).
- Plain consequence: institutional money always creates tax paper.
  A fiscal sponsor handles grant administration but payments to the
  individual still generate tax forms.

## 7. Fiscal sponsorship

A registered nonprofit administers funds for a project that has no
entity: funder pays sponsor, sponsor pays project costs, sponsor
takes a fee, commonly 7–15% (8–10% typical on Open Collective hosts;
Open Source Collective reported at 10%). Open Collective Foundation
ceased fiscal sponsorship 2024-09-30 and dissolved 2024-12-31, so
older guidance naming it is stale; verify any host's current status,
mission fit, IP retention (project should retain its IP), stipend
rules, and exit terms before signing. GitHub Sponsors (0% from
personal accounts, reported) is simpler for direct individual
support but is not a grant-administering fiscal sponsor.

## 8. Grant eligibility without an institution

Most federal research grants go to organizations, not unaffiliated
individuals. NSF states unaffiliated individuals are not eligible
for direct funding in current solicitations and encourages
affiliation with an organization able to meet 2 CFR 200. Realistic
routes: fiscal sponsor as applicant, university/lab partner as
applicant with Jacob as collaborator/consultant, funders that
explicitly accept individuals, fellowships/prizes, or forming an
entity that meets the solicitation's eligibility. Always read the
specific solicitation's "Who May Submit" section; eligibility is
per-program, not general.

## 9. SAM.gov / UEI

Needed to apply directly for federal grants/contracts as an entity:
active SAM.gov registration before applying, UEI on every
application, renewed every 365 days, free. Individuals applying as
natural persons are generally exempt, but a sole proprietorship or
LLC applying in its name is an entity and must register.
Subrecipients usually need only a UEI. Allow up to ~10 business
days when validation is clean, longer when it is not. Registration
involves tax/banking details and should be done by Jacob himself;
beware paid "SAM registration" services — the real one is free.

## 10. CRADA process

A Cooperative Research and Development Agreement (15 U.S.C. 3710a)
lets a federal lab and a nonfederal partner collaborate: lab
contributes personnel/facilities/equipment, partner contributes
funds or in-kind resources; the lab provides no direct funding to
the partner. IP rights are negotiated; background IP stays with its
owner, foreground rights and any license option are set in the
agreement, and certain generated data may be protected up to five
years. Process: find lab scientist/technology transfer office,
agree statement of work, identify background IP, negotiate terms,
lab approvals, sign. Work must align with the lab's mission.
See portals/crada.md in this repo for the inquiry route.

## 11. NDA enforceability basics

NDAs are generally enforceable contracts when they define
confidential information specifically, protect a legitimate
interest, are reasonable in scope/duration, have consideration, and
are properly signed (electronic signatures generally valid).
Overbroad "everything is confidential" terms, perpetual terms on
ordinary information, and clauses functioning as non-competes are
the ones courts trim or strike. Mutual NDA fits two-way exchange;
public repo material is never confidential. An NDA controls
disclosure only — it does not transfer IP. See portals/nda.md.

## 12. IP assignment and licensing

Assignment transfers ownership; licensing grants defined use while
ownership stays. Default risks for an independent researcher:
institutional collaboration agreements, sponsored-research terms,
and employment/visiting agreements often claim IP created with
their funds, facilities, or personnel. Before collaborating:
list background IP (SFC, Jacob Method, energy hypothesis, THE_KEY,
archive) in writing, state it remains Jacob L. Farmer's, license
only what the project needs (scope, field, exclusivity, term,
sublicensing, publication rights, attribution), and never sign a
blanket assignment of past/future work for access or review alone.
Payment never buys authorship or endorsement unless explicitly
agreed in a signed writing — and even then, attribution terms in
ATTRIBUTION.md apply.

## Sources (accessed 2027-01-01)

- Copyright fees/timing: https://knowpowers.com/guides/copyright-registration-self-published-book/ ; https://kudonovel.com/guides/how-much-does-it-cost-to-copyright-a-book
- Zenodo DOI: https://www.pyopensci.org/lessons/package-share-code/publish-share-code/cite-code.html ; https://buckai-observatory.org/buckai-open-source-handbook/steps/02_zenodo_doi.html
- ORCID: https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it
- Trademark: https://namesniper.pro/blog/how-to-trademark-a-business-name ; https://fractionallegalteam.com/guides/trademark-registration
- Arkansas entities: https://www.sos.arkansas.gov/business-commercial-services-bcs/frequently-asked-questions-faqs/corporations-faqs ; https://yclcpa.com/en/llcar
- W-9/1099: https://solopaycalc.com/guides/w9-and-1099-nec-freelancer-compliance-checklist-2027 ; https://www.rfg.tax/insights/1099-nec-compliance-guide
- Fiscal sponsorship: https://opencollective.com/foundation ; https://goodkeep.org/blog/open-collective-foundation-alternatives ; https://dev.to/saifuddin/the-grant-form-asks-for-your-organisations-name-you-dont-have-one-1f3i
- Grant eligibility: https://www.nsf.gov/funding/opportunities/amtry-archaeometry/nsf23-573/solicitation
- SAM.gov/UEI: https://grantwritingcompany.com/sam-gov-registration-for-grants/ ; https://legalclarity.org/what-is-a-unique-entity-identifier-uei/
- CRADA: https://www.energy.gov/gc/laboratory-partnering ; https://www.nimh.nih.gov/research/research-conducted-at-nimh/collaborations-and-partnerships/cooperative-and-development-research-agreements/how-and-when-to-use-a-crada
- NDA: https://outsideipcounsel.com/guides/nda-that-holds-up/ ; https://shop.theboutiquelawyer.com/blogs/tbl-blog/confidentiality-agreements-enforceable
- IP ownership: https://www.techtransfer.org.au/events/education-courses/ip-commercialisation-training/ip-basics/ip-ownership/
