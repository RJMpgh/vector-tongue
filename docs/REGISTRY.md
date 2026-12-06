# VT Registry — the public record

The Vector Tongue Transparency Registry is a public, append-only,
hash-chained log of model-change assurance events: audits, monitor runs,
verifications, and dated milestones. It is module 3 of the product
definition in [PRODUCT.md](PRODUCT.md) — Certificate Transparency for AI
model changes.

The log lives in [`registry/entries.json`](../registry/entries.json). The
loader and verifier live in
[`src/vector_tongue/registry.py`](../src/vector_tongue/registry.py), and the
format is described by
[`schemas/vt-registry.schema.json`](../schemas/vt-registry.schema.json).

## How the chain works

Each entry records a sequence number, the date of the event, the date it
was recorded, a claim stated as a fact, and an evidence reference (a file
and its SHA-256, or a commit) that lets anyone check the claim
independently.

Entries are linked by SHA-256 hashes:

- `entry_hash` is the SHA-256 of the entry object without its `entry_hash`
  field, serialized as JSON with sorted keys, separators `(",", ":")`, and
  UTF-8 encoding.
- Each entry's `prev_hash` is the previous entry's `entry_hash`. The
  genesis entry's `prev_hash` is 64 zero characters.
- Changing any byte of any earlier entry changes its hash and breaks every
  link after it, so the log cannot be quietly rewritten or backdated.

The chain proves that a record existed in this form when it was appended
and has not been altered since. It does **not** prove a claim inside an
entry is true — that is what the evidence reference is for.

The calibration layer underneath is the Marlerian Anchor Registry
([MARLERIAN_ANCHOR_REGISTRY.md](MARLERIAN_ANCHOR_REGISTRY.md),
`anchors/marlerian-baseline-v0.1.json`): declared, versioned reference
anchors that audit and monitor records are graded against.

## How to verify it

```bash
PYTHONPATH=src python3 -c "
from vector_tongue.registry import verify_registry
print(verify_registry('registry/entries.json'))
"
```

A valid chain prints a summary ending in the current head hash. Any
altered entry, broken link, or out-of-order sequence raises
`TransparencyRegistryError`. The full test suite, including the registry
tests, runs with:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

## The seed (December 6, 2026)

The registry was seeded with five entries, recorded 2026-12-06:

| Seq | Event date | Entry |
|----:|------------|-------|
| 0 | 2025-08-05 | Genesis — Vector Tongue's public disclosure; the chain starts here |
| 1 | 2026-11-17 | Repository verification — clone matched snapshot commit `8de378e`, 34/34 tests pass |
| 2 | 2026-11-29 | Anchor registry verification — branch commit `14aa781`, 48/48 tests pass; adapted port on main |
| 3 | 2026-12-02 | Product definition published (`docs/PRODUCT.md`) |
| 4 | 2026-12-06 | This seed, with the status below stated on the record |

## Honest status

- Seeded by the steward (RJ Marler) from his own dated record. Every claim
  in the seed entries is checkable against the cited file or commit.
- **No paid attestations. No external entries. No customers yet.**
  Commercial success is NOT_MEASURED until someone pays.
- Level 4 of the claims ladder — predicting a real target model better
  than baselines on held-out prompts — is **not yet established**
  (see [CLAIMS_AND_LIMITATIONS.md](CLAIMS_AND_LIMITATIONS.md)). Nothing in
  this registry claims otherwise.
- Entries are append-only. Corrections, if ever needed, are made by
  appending a new entry that references the old one — never by editing
  history.
