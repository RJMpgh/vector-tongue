# Vector Tongue — Product Definition

One product, four modules, one job: **produce dated, reproducible evidence
of how an AI system's behavior changes over time, and make that evidence
checkable by anyone.**

Everything here is labeled with its real status. Prices marked *proposed*
are not in effect until RJ sets them. Claims stay inside
[CLAIMS_AND_LIMITATIONS.md](CLAIMS_AND_LIMITATIONS.md).

## The modules

### 1. VT Audit — the founding offer (LIVE)

A one-time Model Migration Audit on a customer's own model change:
current vs candidate comparison on a representative prompt set, behavioral
regression and high-risk prompt map, evidence grade, explicit release-gate
verdict, machine-readable JSON, executive report, 45-minute review.

- **Price: $1,500 for each of the first three pilots** (see
  [FOUNDING_PILOT.md](FOUNDING_PILOT.md)).
- Status: offer live. Delivery is semi-automated today: the pipeline runs
  the comparisons; a human assembles the first reports while the workflow
  is hardened into the automated path below.

### 2. VT Monitor — the subscription node (DESIGNED, NOT BUILT)

The same audit, running on a schedule against a customer's live models.
Catches provider-side changes the customer never made and never announced:
version swaps, checkpoint updates, policy-prompt edits. Each run produces
a drift report and an alert when behavior moves past the customer's own
thresholds.

- *Proposed price: monthly per monitored model pair; founding-cohort
  pricing set with the first three pilot customers.*
- Status: design only. Built from the audit pipeline once the pilots prove
  it. This is the module that runs with RJ out of the loop.

### 3. VT Registry — the public record (SEEDING)

Every audit and monitor run can write its result — model versions, date,
evidence grade, verdict, hash of the record — into a public, append-only,
hash-chained registry (the Marlerian Anchor Registry is the chain
mechanism). Anyone can verify that a record existed on a date and has not
been altered since.

This is Certificate Transparency for AI model changes. Its value is its
history: it cannot be backdated or cloned, and it starts from Vector
Tongue's August 5, 2025 public disclosure.

- *Proposed revenue: per-attestation write fees; paid API access for
  enterprises, auditors, and insurers who check records at scale.*
- Status: seeding from the anchor registry work. No paying users yet.

### 4. SDL Sense Monitor — the Semantic Drift Lab module (RESEARCH)

Word counts miss the change that matters: a word can keep its frequency
while its *meaning distribution* moves. The Semantic Drift Lab's SDL-002
Semantic Conservation Test measures whether a term's underlying functions
(e.g., "must" as legal obligation vs. political persuasion vs. epistemic
certainty) shift while its surface form stays stable, using sense
distributions and Jensen–Shannon divergence against synthetic ground
truth.

- Status: research, early proof of concept. Detection of a known sense
  shift is the next milestone and is **not yet demonstrated** (audit
  SDL-001, December 2, 2026). Nothing in this module is sold until it is.

## How it runs itself (the end-state RJ set, December 1, 2026)

```text
scheduled run ──► model comparison ──► evidence grading ──► report
      │                                                    │
      └────► hash-chained registry record ◄────────────────┘
      │
      └────► alert on threshold breach ──► Stripe billing (subscription)
```

Human involvement target: zero in delivery. Humans appear only where the
law or trust requires it — the first customers, disputes, and the research
milestones that make the evidence worth buying.

## What this product is not

- Not a compliance certification for the EU AI Act, Local Law 144, or any
  other law. It produces decision-support evidence a compliance process
  can use (see [WHY_2027.md](WHY_2027.md)).
- Not a promise that a passing gate means a system is unbiased or safe.
- Level 4 of the claims ladder — predicting a real target model better
  than baselines on held-out prompts — is **not yet established**. The
  founding pilots exist to run exactly that test.
