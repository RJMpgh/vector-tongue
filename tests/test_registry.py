import copy
import json
import os
import unittest

from vector_tongue.registry import (
    GENESIS_PREV_HASH,
    TransparencyRegistry,
    TransparencyRegistryError,
    build_entry,
    compute_entry_hash,
    load_registry,
)


class TestTransparencyRegistry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path = os.path.join(
            os.path.dirname(__file__), "..", "registry", "entries.json"
        )
        with open(cls.path, "r", encoding="utf-8") as f:
            cls.payload = json.load(f)

    def test_seed_loads_and_chain_verifies(self):
        summary = load_registry(self.path).summary()
        self.assertEqual(summary["registry_id"], "vector-tongue-transparency-registry")
        self.assertEqual(summary["status"], "seeded")
        self.assertEqual(summary["steward"], "RJ Marler")
        self.assertEqual(summary["entry_count"], 5)
        self.assertTrue(summary["chain_valid"])
        self.assertEqual(summary["head_hash"], self.payload["entries"][-1]["entry_hash"])

    def test_genesis_starts_from_disclosure(self):
        genesis = self.payload["entries"][0]
        self.assertEqual(genesis["type"], "genesis")
        self.assertEqual(genesis["event_date"], "2025-08-05")
        self.assertEqual(genesis["prev_hash"], GENESIS_PREV_HASH)

    def test_seed_event_dates_in_order(self):
        dates = [e["event_date"] for e in self.payload["entries"]]
        self.assertEqual(
            dates,
            ["2025-08-05", "2026-11-17", "2026-11-29", "2026-12-02", "2026-12-06"],
        )

    def test_tampered_claim_rejected(self):
        payload = copy.deepcopy(self.payload)
        payload["entries"][1]["claim"] = "Altered after the fact."
        with self.assertRaisesRegex(TransparencyRegistryError, "altered"):
            TransparencyRegistry.from_dict(payload)

    def test_broken_link_rejected(self):
        payload = copy.deepcopy(self.payload)
        payload["entries"][2]["prev_hash"] = "f" * 64
        with self.assertRaisesRegex(TransparencyRegistryError, "chain is broken"):
            TransparencyRegistry.from_dict(payload)

    def test_out_of_order_seq_rejected(self):
        payload = copy.deepcopy(self.payload)
        payload["entries"][3]["seq"] = 7
        payload["entries"][3]["entry_hash"] = compute_entry_hash(payload["entries"][3])
        with self.assertRaisesRegex(TransparencyRegistryError, "sequential"):
            TransparencyRegistry.from_dict(payload)

    def test_append_round_trip(self):
        registry = load_registry(self.path)
        new_entry = build_entry(
            seq=len(registry.entries),
            event_date="2026-12-06",
            recorded_date="2026-12-06",
            entry_type="note",
            claim="Test-only append.",
            evidence={"type": "test", "ref": "tests/test_registry.py"},
            prev_hash=registry.head_hash,
        )
        payload = copy.deepcopy(self.payload)
        payload["entries"].append(new_entry)
        extended = TransparencyRegistry.from_dict(payload)
        self.assertEqual(extended.summary()["entry_count"], 6)
        self.assertEqual(extended.head_hash, new_entry["entry_hash"])


if __name__ == "__main__":
    unittest.main()
