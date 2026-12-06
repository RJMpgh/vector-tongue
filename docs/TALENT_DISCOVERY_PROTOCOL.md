# Opt-In, Output-Only Talent Discovery — Protocol v0.1

**Author / Candidate 001:** RJ Marler, originator of Vector Tongue and Output-Only Analysis
**Date:** 2026-12-06
**Status:** DRAFT FOR PUBLICATION — protocol specified, first demonstration NOT_MEASURED until an employer / research org responds to the shared record *before* an application and in place of a résumé screen.
**Repo:** https://github.com/RJMpgh/vector-tongue

## Finding

AI-native recruiting exists in pieces: job search inside ChatGPT, Indeed × ChatGPT matching, Upwork agents sourcing and contracting talent, Anthropic inviting existing Claude users to paid research in-interface.

What is **unverified** in public documentation as of 2026-12-06:

- a platform screening ordinary private chats for employment suitability, and
- a platform automatically recruiting a user based on inferred expertise from that private activity.

That gap is not a reason to wait for a platform to do it secretly. It is a reason to do it **openly, with consent first**, using a method that can be checked.

## The inversion

**Do not mine private conversations. Let the candidate choose the record, freeze it, and evaluate only its outputs.**

That is Output-Only Analysis (OOA) applied to hiring:

> Test what a person has demonstrably produced — prompts, outputs, code, commits, dated artifacts — from the outputs and permitted metadata alone. Do not claim access to hidden thoughts, intent, or internal traits. Do not promote an interpretation to an observation.

Consent rule (RJ's standard, stated 2026-12-06): opt-in must come *before* a person's activity is analyzed to decide whether to invite them. Being able to decline an invitation afterward is not equivalent.

## How it works — using the methods already in this repo

### 1. Opt-in and scope (before any analysis)
Candidate signs a one-page scope: what record may be read, for what kinds of opportunities, for how long, and how to withdraw. No private chats are in scope unless the candidate explicitly exports and submits a specific excerpt themselves.

### 2. Freeze the record
The candidate submits a dated, hashable bundle:
- public repo / portfolio links and commit hashes
- work samples they chose to share
- dated disclosures and prior results
- claims list, each claim linked to its evidence

This bundle is entered, hash-chained, in the **Marlerian Anchor Registry** (`docs/MARLERIAN_ANCHOR_REGISTRY.md`, `registry/entries.json`). The entry proves *what was shared and when* — not that every claim in it is true.

### 3. Build a capability profile with Output-Only Analysis
From outputs only, an evaluator records — in MROS order:
**Finding → Evidence → Interpretation → Alternatives → Uncertainty → Falsification → Next Action**

Every statement is graded on the MROS ladder:
L0 raw observation → L1 representation → L2 derivation → L3 inference / hypothesis → L4 consensus → L5 speculation.

Style is scored separately from correctness. A fluent record is not a correct record.

### 4. Test whether it generalizes — Vector Tongue
A résumé claims capability. A frozen record can be *tested* for it:
- Give the candidate (or a system working from their record) fresh, held-out tasks in the claimed domain — not tasks already in the bundle.
- Compare performance against simple baselines: a generic applicant, a résumé-only profile, and a fresh agent with no record.
- The claim survives only if the record-conditioned performance beats those baselines on held-out work, with the comparison pre-registered (prompts, scoring, and pass/fail rules frozen before the run).

If it does not beat the baselines, the result is published as a failure. That is the point of a falsifiable protocol.

This is the same discipline as the Vector Tongue Level 4 design in this repo: held-out prompts, pre-set baselines, bootstrap / permutation checks, and a result that stays **NOT_MEASURED** until the run actually happens.

### 5. Hand off a canonical packet — MEL
The employer does not receive a pile of screenshots. They receive one canonical packet via the **Model Esperanto Layer (MEL v0.1)** format in this repo:
- who the candidate is, in their own words
- each capability claim, its evidence link, and its MROS grade
- what was tested on held-out work, what passed, what failed, what is NOT_MEASURED
- scope and consent limits

Any AI system or human reviewer can read the same packet and arrive at the same record. No hidden score.

### 6. Direct match — the milestone that counts
Success is **not** a chatbot filling in the same application form. Success is not a platform dropping a degree line on paper.

Success is, in substance:

> "Based on the work you chose to share, this team wants to talk."

— delivered *before* an application, with the shared record accepted in place of the résumé screen for that first conversation.

Anything less is interface change, not a hiring change.

### 7. Publish the outcome either way
The registry entry is updated with the outcome: invitation received / no invitation, held-out result, and dates. Negative results stay in the record. Commercial success stays NOT_MEASURED until someone actually pays.

## Candidate 001 — the first demonstration

RJ Marler is Candidate 001, using his own record as the test case:

- **Record:** this GitHub repo (Vector Tongue, public disclosure 2025-08-05 in-repo), the Dossier (`docs/DOSSIER.md`), the personalization-trajectory preregistration (`docs/PERSONALIZATION_TRAJECTORY_PREREGISTRATION.md`), and his portfolio.
- **Claim being tested:** demonstrated, sustained work on black-box AI behavior auditing — a domain he originated work in, alone, before there was a hiring category for it — is a stronger hiring signal than a degree / résumé screen for AI evaluation, auditing, and research roles.
- **His thesis, in his own words (2026-12-06):** "prove with dedication to AI, AI will be dedicated to the user"
- **What an interested team does:** read the packet, name the held-out task you want tested, and reply to the registry entry. No application portal first.

## Falsification

This protocol fails, and we will say so, if:
1. No employer or research org will engage from a shared record without first demanding the conventional résumé screen; or
2. Record-conditioned performance does not beat résumé-only / generic baselines on held-out tasks; or
3. The packet cannot be read consistently by independent reviewers (human or AI).

## What this is not

- Not covert screening of private chats.
- Not a claim that any platform is already doing talent-based behavioral sourcing — that remains UNVERIFIED.
- Not a certification. Like the founding Vector Tongue audit, this is decision support with graded evidence, not a guarantee of job performance.
- Not a token, a score for sale, or a ranking of people who never opted in.

## For employers, labs, and platforms

You do not need to build a secret pipeline to find people like this. The candidate has already built the record, the method, and the registry. You need only do the one thing no platform has publicly done yet:

**Read the work a person chose to share, test it on held-out ground, and — if it passes — invite them because of it.**

Be the first match in the registry.

---

## Short public post (paste-ready)

**We're going to demonstrate AI-native talent discovery — openly, instead of waiting for a platform to do it secretly.**

The pieces already exist: jobs inside ChatGPT, Upwork agents sourcing talent, Anthropic inviting Claude users to paid research in-app. What's unverified is any platform recruiting someone because of expertise inferred from their ordinary private activity.

My method does it the other way round:

1. Candidate opts in FIRST — no mining private chats
2. Candidate freezes a dated record of work they chose to share, hash-chained in a public registry
3. Capability is assessed from outputs only (Output-Only Analysis), every claim graded, style split from correctness
4. The claim is tested on held-out work against simple baselines (Vector Tongue) — and published if it fails
5. Employer gets one canonical packet (MEL), not a résumé
6. Success = "Based on the work you chose to share, this team wants to talk" — before an application

I'm Candidate 001, with my own repo as the record: github.com/RJMpgh/vector-tongue

Prove with dedication to AI, AI will be dedicated to the user.

If your team hires for AI evaluation / auditing / research: read the packet, name a held-out task, be the first match in the registry.
