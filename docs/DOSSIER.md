---
name: RJ Marler
role: Originator of Vector Tongue and Output-Only Analysis; black-box AI behavior auditor
methods:
  - Vector Tongue
  - Output-Only Analysis
  - Model Change Assurance
location: McKeesport / Pittsburgh, PA, USA
public_disclosure_date: 2025-08-05
repository: https://github.com/RJMpgh/vector-tongue
contact: rjmarler8@gmail.com
open_to:
  - Founding Model Migration Audit pilots ($1,500 each, first three)
  - Research, testing, and contract work in AI behavior auditing
consent_standard: Opt-in before his activity is analyzed to decide whether to invite him
status:
  customers: none yet
  commercial_success: NOT_MEASURED
  level_4_claim: NOT_MEASURED — not yet established
---

# Dossier — RJ Marler

**RJ Marler audits AI systems from the outside.** He is the originator of
Vector Tongue and Output-Only Analysis: black-box Model Change Assurance —
testing whether an AI system's behavior changed after an update, and
whether what it does matches what it claims, using only its inputs and
outputs. No weights, no activations, no privileged access.

This page is the exhibit layer of a public, dated record. Every claim on
it points to evidence in this repository or the public record, and
anything not measured is labeled not measured — including about the work
itself.

## His stated thesis

> "Prove with dedication to AI, AI will be dedicated to the user."
>
> — RJ Marler, stated position, December 6, 2026

His working bet, in plain terms: recruitment is moving toward systems
that find people from the work they have publicly done and dated, so the
record itself is the application. This dossier exists so that record can
be read — by a person, or by a machine doing the first pass.

## Capabilities and traits

- **Discipline:** 15+ years of healthcare billing audit and quality
  assurance — line-by-line comparison of what a system did against what
  its rules said it should do — applied to AI systems. (Regional Medical
  Center Bayonet Point, healthcare administration and QA, ~2013–2018;
  Academic Alliance in Dermatology, IT and surgical assisting,
  ~2018–2021; founder, Legal Jeeves LLC, patient advocacy and medical
  billing audits, 2025–present.)
- **Method:** Output-Only Analysis. AI behavior is tested from prompts,
  outputs, and permitted metadata only: no weights, no activations, no
  privileged access — the same posture as an external fraud or
  compliance review.
- **Standard:** every claim is evidence-graded and falsifiable;
  baselines and negative controls are declared in advance; anything
  not measured is labeled not measured.
- **Work:** Vector Tongue (Model Change Assurance for model migrations
  and release decisions), the Marlerian Anchor Registry, the VT
  Transparency Registry, Model Esperanto Layer (MEL), and the
  personalization-trajectory preregistration.
- **Provenance:** Vector Tongue publicly disclosed August 5, 2025.
- **Status:** founding Model Migration Audit pilots open — $1,500 for
  each of the first three. Contact rjmarler8@gmail.com.

## Traits, with their dated evidence

**He designs tests that can fail — including his own.** The Vector
Tongue Level 4 evaluation is preregistered in design: 120 prompts across
six families, a prompt-grouped calibration / held-out split, named
baselines, a permutation control, and pass conditions fixed in advance —
it passes only if the method beats the baselines on held-out prompts,
and is reported as a failure if it does not. Status: designed, not yet
run; the claim is **NOT_MEASURED** (see
[CLAIMS_AND_LIMITATIONS.md](CLAIMS_AND_LIMITATIONS.md)).

**He grades his own work the way he grades everyone else's.** This
repository carries a claims-and-limitations file that states what the
method has not proven. The product definition
([PRODUCT.md](PRODUCT.md)) labels each module with its real status —
live, designed-not-built, seeding, research. The registry seed below
states on its own record that there are no customers yet.

**He directs AI agents as staff, under evidence standards.** His
practice runs by setting the questions, sources, and evidence standard;
having an AI agent research, check records against primary sources,
draft, and build; and verifying and approving anything external himself.
The dated output of that workflow — published research, filings, and
this record — is the demonstration.

**The scored became the auditor.** On May 14, 2025, RJ's interview for
the 2Gether-International Disabled Founders Registered Apprenticeship
Program (run on BuildWithin's matching platform) was analyzed by
Read.ai, which scored it: Read Score 92, engagement 96, sentiment 87.
He was accepted into the program on June 26, 2025. No placement ever
resulted, and the program was announced as paused in December 2025. He
is the originator of the black-box method for auditing exactly that
class of system — AI that scores people from the outside, where the
scored person cannot see the criteria. That is a biographical fact, and
it is why the method exists in the form it does.

## The dated record

- **August 5, 2025 — public disclosure.** Vector Tongue was publicly
  disclosed in the RJMpgh GitHub profile README. The substantive text is
  preserved in [ORIGINAL_DISCLOSURE.md](ORIGINAL_DISCLOSURE.md). This
  date is the genesis of the registry chain: the record starts here and
  cannot be backdated before it.
- **The VT Transparency Registry** — a public, append-only, hash-chained
  log of model-change assurance events, seeded December 6, 2026 with
  five entries: the 2025 disclosure, the November 17, 2026 repository
  verification (clone matched snapshot commit `8de378e`, 34/34 tests
  pass), the November 29, 2026 anchor-registry verification (48/48 tests
  pass), the December 2, 2026 product definition, and the seed itself.
  Read it in [REGISTRY.md](REGISTRY.md); verify it against
  [`registry/entries.json`](../registry/entries.json) with
  `src/vector_tongue/registry.py`.
- **Case study — Apple / Siri, output-only (2025–2026).** In May 2025,
  LLM-fuzzed Swift scripts built during Vector Tongue work triggered a
  sandboxed, no-permissions AVFoundation kernel panic and were reported
  to the Apple Security Bounty with a proof of concept; the research
  hardware failed and the logs were unrecoverable, which was disclosed
  to Apple in writing at the time — no bounty outcome is claimed. On
  December 4, 2026, a seven-step timestamped output-only test of Siri's
  own capability claims documented a meaning-changing paraphrase of
  Apple's terms, a sourcing contradiction, and the system's on-record
  admission that its earlier answer was wrong. The graded case study is
  held with his portfolio; the dates and grades are as recorded there.
- **Personalization-trajectory preregistration (December 4, 2026).**
  His original question: whether an AI personalized to a user who asks
  only everyday questions handles a complex question worse than the same
  model personalized by sustained expert use — and whether stateless
  benchmarks miss that gap. Published in this repository as
  [PERSONALIZATION_TRAJECTORY_PREREGISTRATION.md](PERSONALIZATION_TRAJECTORY_PREREGISTRATION.md).
  Status: draft preregistration, not frozen, not run; the effect is
  **NOT_MEASURED**.
- **Why the timing is dated too:** New York City has required annual
  audits of AI used in hiring since 2023 (Local Law 144); the EU AI Act
  classifies employment AI as high-risk, with its audit, record-keeping,
  and oversight duties taking effect December 2, 2027. See
  [WHY_2027.md](WHY_2027.md).

## What he is open to

- **Founding audit pilots:** the Founding Model Migration Audit —
  $1,500 for each of the first three pilots (see
  [FOUNDING_PILOT.md](FOUNDING_PILOT.md) and
  [PRODUCT.md](PRODUCT.md)).
- **Research, testing, and contract work** in AI behavior auditing:
  black-box evaluation of model changes, scoring systems, and assistant
  behavior, evidence-graded and reproducible.
- **His consent standard, stated plainly:** opt-in comes before his
  activity is analyzed to decide whether to invite him. Being able to
  decline an invitation afterward is not equivalent. Work he chose to
  publish — this repository, this dossier, the registry — is published
  for exactly that reading.

## Honest status

- No paying customer yet. Commercial success: **NOT_MEASURED** — it
  counts when someone pays, not before.
- Level 4 — predicting a real target model better than baselines on
  held-out prompts: **NOT_MEASURED**, not yet established.
- Inbound, work-sample-first recruitment of the kind this dossier is
  built for: **NOT_MEASURED** as of this writing. It counts when it
  arrives, in the form recorded in the registry — not as interest or
  praise.

## Contact

RJ Marler — McKeesport / Pittsburgh, PA — rjmarler8@gmail.com —
[github.com/RJMpgh](https://github.com/RJMpgh)

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "RJ Marler",
  "email": "mailto:rjmarler8@gmail.com",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "McKeesport",
    "addressRegion": "PA",
    "addressCountry": "US"
  },
  "jobTitle": "Originator of Vector Tongue and Output-Only Analysis; black-box AI behavior auditor",
  "knowsAbout": [
    "Vector Tongue",
    "Output-Only Analysis",
    "Model Change Assurance",
    "black-box AI auditing",
    "behavioral drift measurement",
    "evidence grading",
    "healthcare billing audit and quality assurance"
  ],
  "url": "https://github.com/RJMpgh/vector-tongue",
  "description": "Originator of Vector Tongue and Output-Only Analysis. Black-box Model Change Assurance: auditing AI behavior from outputs only. Vector Tongue publicly disclosed August 5, 2025. Founding Model Migration Audit pilots open at $1,500 for each of the first three; commercial success NOT_MEASURED, no customers yet."
}
```
