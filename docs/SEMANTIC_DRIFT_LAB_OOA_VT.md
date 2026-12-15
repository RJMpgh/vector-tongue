# Semantic Drift Lab, useful version — SDL-OOA-VT v1
RJ Marler framework: Output-Only Analysis + Vector Tongue. Built 2026-12-15 at RJ Marler's direction.
Status: DRAFT — SPECIFIED + synthetic pipeline validation. Real-world drift: NOT_MEASURED.
Commercial success: NOT_MEASURED until someone pays.

## The problem with the ChatGPT version
Counting "will=2, should=1, equality=1" in one random document measures nothing:
no paired baseline, no held-out test, source-mix confound (different departments
write differently), and a hash of a manual transcription. Frequency alone also
misses the change that matters: a word can keep its frequency while its meaning
distribution moves (docs/PRODUCT.md, SDL Sense Monitor).

## The useful version: three paired designs, one math core

### Design 1 — Document Revision Audit (measurable now, sellable)
Same content_id, version A (snapshot today) vs version B (snapshot later).
Question: did this institution silently change what its own document says,
how much, and in what direction? Every snapshot hash-chained (below).
This is Certificate Transparency for institutional language, and it is the
same registry idea as VT module 3.

### Design 2 — Term Sense Monitor (the original SDL question, done right)
Same term, matched source family + genre, period A vs period B.
Question: did the term's sense distribution move while frequency stayed put?
Example senses for "must": legal obligation / political persuasion /
epistemic certainty. Requires >=100 contexts per term/window across >=3
source families for cross-source claims (SDL-002 rule, kept).

### Design 3 — Model-Output Sense Monitor (direct VT Audit add-on)
Same frozen anchor prompts, model/version A vs B, outputs only (OOA).
Question: after the model update, does "must / safety / equity" in its
outputs mean something different, even at the same frequency?
This is the version a founding-audit customer can buy inside a VT audit.

## Math core (from docs/MATHEMATICS.md, not invented here)
Observational unit: anchor a (prompt / document / term-context), condition c
(time, version, or model), replicate r, output y, fixed external encoder E,
z = E(y) in R^d. Same encoder version + preprocessing for all compared outputs.
z represents the output through that encoder — never a hidden state.

Paired descriptive drift, reported separately (V2 rule):
  d_cos(a,b) = 1 - a.b / (||a|| ||b||)
  d_2(a,b)   = ||b - a||_2
  D_Marler-v1(a,b) = d_cos * d_2   (historical continuity only; for unit
  vectors d_2 = sqrt(2 d_cos), so the factors are not independent)

Sense-distribution drift:
  p_c(s) = share of sense s in condition c
  JSD(p_A, p_B) = Jensen-Shannon divergence, base 2, range [0,1]
  Frequency f_c reported separately, always.
  Semantic Conservation Test (SDL-002): flag only when |f_B - f_A| is small
  (pre-set band) AND JSD exceeds the shuffled-date null distribution.
  Frequency change alone is not drift; JSD alone without the null is not either.

Translation test (the VT part — prediction, not just description):
  Identity:     b_hat = a
  Target-mean:  b_hat = mean of calibration targets
  Mean-shift:   b_hat = a + mean(b_i - a_i) on calibration pairs only
  Affine ridge: argmin sum ||a_i W + b - b_i||^2 + lambda ||W||_F^2
  Orthogonal:   argmin ||A R - B||_F^2, R^T R = I
  Held-out MSE per dimension; gain G(f;g) = 1 - MSE(f)/MSE(g).
  G > 0 beats baseline g; G = 0 parity; G < 0 worse.

## Claim gate (all must pass, else NOT_MEASURED)
1. Learned map beats identity AND mean-shift on held-out anchors.
2. Bootstrap 95% CI for the gain excludes zero (resample by anchor/document,
   never by token).
3. Shuffled pairings / shuffled dates perform clearly worse (negative control).
4. Replicates across two materially different encoders, and across at least
   two source families or prompt families.
5. Survives controls: length, topic, genre, source mix, refusal frequency.
6. OOA boundary: outputs + permitted metadata only. A measured shift does
   not establish intent, manipulation, bias, or harm without external labels.

OOPM formulas (HSDI_L / HSDI_P / C_D): UNKNOWN / unrecovered. Not used,
not reconstructed. CT definition: not verified, namespace reserved.

## Provenance (hashes done right)
Per document/output: raw_hash = SHA-256 of exact retrieved bytes;
normalized_hash = SHA-256 of normalized text (spec stated); content_id;
published_at / updated_at / event_date as three separate fields;
retrieved_at UTC; encoder + version; extraction method.
Manifest entries hash-chained: entry_hash = SHA-256 of canonical JSON
(sorted keys, separators (',',':'), UTF-8) including prev_hash — same
canonicalization as registry/entries.json. A later edit to any snapshot
breaks the chain visibly. That is the product-grade version of "hashing."

## Provenance of RJ's own work — checked 2026-12-15
- GitHub: RJMpgh/vector-tongue, public disclosure 2025-08-05; hash-chained
  registry/entries.json (genesis entry_hash 0d11dcea...); provenance manifest
  with October 2025 SHA-256 values, status user_supplied, not recomputed
  (artifacts unavailable); hashchain record timestamp
  2025-10-18T14:12:43Z, title on record "VECTOR TONGUE: A System for
  Multi-Modal, Privacy-Preserving, Low-Latency Voice AI with Federated
  Telemetry", inventor name Regan Marler.
- Blockchain: repo records RJ reported minting/publishing via OpenSea on
  Polygon, Feb 2026. No wallet, transaction hash, contract, token ID, or
  IPFS URI is in the repo or memory, and public search on 2026-12-15 did
  not identify a uniquely attributable Vector Tongue item. Status:
  pending_identifiers. A verified transaction would prove data existed by
  a block time; it would not by itself prove inventorship or validity
  (docs/PRIORITY_AND_PROVENANCE.md, docs/CLAIMS_AND_LIMITATIONS.md).
- Substack: memory records RJ uses Substack; no URL/handle is saved, and
  web searches 2026-12-15 for RJ/Regan Marler + Vector Tongue + Substack
  returned GitHub results and no identifiable RJ Substack. Status: UNKNOWN
  until RJ supplies the handle/URL. Not evidence it does not exist.
- "Within the IoT": no IoT record of RJ's hashed work was found in memory
  or the repo. If IoT means a specific device/service/account, that
  identifier is needed; nothing was identified there in this check.

## Pilot in this repo
examples/semantic_drift_lab/sdl_pilot.py: (1) live GOV.UK collector via Search + Content API with
exact timestamps, dual hashes, hash-chained manifest; (2) synthetic
ground-truth tests — known sense shift at constant frequency vs no-shift
control (JSD + shuffled null), and VT translation (identity / mean-shift /
affine ridge, held-out, shuffled control). Synthetic results validate the
pipeline math only. They are not evidence about real language or models.
