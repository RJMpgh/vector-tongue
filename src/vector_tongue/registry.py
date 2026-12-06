"""Vector Tongue Transparency Registry: an append-only, hash-chained log.

This module implements the chain mechanism for VT Registry (module 3 of
docs/PRODUCT.md): a public record in which every entry carries the SHA-256
hash of the previous entry, so an entry's position and content can be
verified after the fact and the log cannot be quietly rewritten or
backdated. It is the transparency-log companion to the Marlerian Anchor
Registry (see anchors.py), which provides the calibration anchors.

An entry hash is the SHA-256 of the entry object without its ``entry_hash``
field, serialized as JSON with sorted keys, separators (",", ":"), and
UTF-8 encoding. The genesis entry's ``prev_hash`` is 64 zero characters.

The chain proves that a record existed in this form at the point it was
appended and has not been altered since. It does not prove the claim inside
an entry is true; each entry carries an evidence reference so the claim can
be checked independently.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Dict, List

GENESIS_PREV_HASH = "0" * 64
_HASH = re.compile(r"^[0-9a-f]{64}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class TransparencyRegistryError(ValueError):
    """Raised when a transparency registry violates its declared contract."""


def _text(obj: Dict[str, Any], key: str, context: str) -> str:
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise TransparencyRegistryError(f"{context}.{key} must be non-empty text")
    return value.strip()


def _iso_date(obj: Dict[str, Any], key: str, context: str) -> str:
    value = _text(obj, key, context)
    if not _DATE.fullmatch(value):
        raise TransparencyRegistryError(f"{context}.{key} must be an ISO date (YYYY-MM-DD)")
    try:
        date.fromisoformat(value)
    except ValueError:
        raise TransparencyRegistryError(f"{context}.{key} is not a real calendar date")
    return value


def canonical_entry_bytes(entry: Dict[str, Any]) -> bytes:
    """Serialize an entry (without its hash) exactly as the chain hashes it."""
    payload = {k: v for k, v in entry.items() if k != "entry_hash"}
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def compute_entry_hash(entry: Dict[str, Any]) -> str:
    """SHA-256 hex digest of an entry's canonical form (hash field ignored)."""
    return hashlib.sha256(canonical_entry_bytes(entry)).hexdigest()


@dataclass(frozen=True)
class RegistryEntry:
    seq: int
    event_date: str
    recorded_date: str
    entry_type: str
    claim: str
    evidence: Dict[str, Any]
    prev_hash: str
    entry_hash: str

    @classmethod
    def from_dict(cls, payload: Dict[str, Any], *, context: str) -> "RegistryEntry":
        if not isinstance(payload, dict):
            raise TransparencyRegistryError(f"{context} must be an object")
        seq = payload.get("seq")
        if not isinstance(seq, int) or isinstance(seq, bool) or seq < 0:
            raise TransparencyRegistryError(f"{context}.seq must be a non-negative integer")
        evidence = payload.get("evidence")
        if not isinstance(evidence, dict):
            raise TransparencyRegistryError(f"{context}.evidence must be an object")
        _text(evidence, "type", f"{context}.evidence")
        _text(evidence, "ref", f"{context}.evidence")
        prev_hash = _text(payload, "prev_hash", context)
        entry_hash = _text(payload, "entry_hash", context)
        for key, value in (("prev_hash", prev_hash), ("entry_hash", entry_hash)):
            if not _HASH.fullmatch(value):
                raise TransparencyRegistryError(f"{context}.{key} must be a 64-char hex SHA-256")
        return cls(
            seq=seq,
            event_date=_iso_date(payload, "event_date", context),
            recorded_date=_iso_date(payload, "recorded_date", context),
            entry_type=_text(payload, "type", context),
            claim=_text(payload, "claim", context),
            evidence=evidence,
            prev_hash=prev_hash,
            entry_hash=entry_hash,
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seq": self.seq,
            "event_date": self.event_date,
            "recorded_date": self.recorded_date,
            "type": self.entry_type,
            "claim": self.claim,
            "evidence": self.evidence,
            "prev_hash": self.prev_hash,
            "entry_hash": self.entry_hash,
        }


@dataclass(frozen=True)
class TransparencyRegistry:
    registry_id: str
    version: str
    status: str
    steward: str
    entries: List[RegistryEntry]

    @classmethod
    def from_dict(cls, payload: Dict[str, Any]) -> "TransparencyRegistry":
        if not isinstance(payload, dict):
            raise TransparencyRegistryError("registry payload must be an object")
        raw_entries = payload.get("entries")
        if not isinstance(raw_entries, list) or not raw_entries:
            raise TransparencyRegistryError("registry.entries must be a non-empty list")
        entries = [
            RegistryEntry.from_dict(item, context=f"entries[{i}]")
            for i, item in enumerate(raw_entries)
        ]
        registry = cls(
            registry_id=_text(payload, "registry_id", "registry"),
            version=_text(payload, "version", "registry"),
            status=_text(payload, "status", "registry"),
            steward=_text(payload, "steward", "registry"),
            entries=entries,
        )
        registry.verify_chain()
        return registry

    def verify_chain(self) -> None:
        """Recompute every hash and link; raise on any mismatch or gap."""
        expected_prev = GENESIS_PREV_HASH
        for position, entry in enumerate(self.entries):
            context = f"entries[{position}]"
            if entry.seq != position:
                raise TransparencyRegistryError(
                    f"{context}.seq is {entry.seq}, expected {position}: entries must be sequential from 0"
                )
            if entry.prev_hash != expected_prev:
                raise TransparencyRegistryError(
                    f"{context}.prev_hash does not match the previous entry's hash: chain is broken"
                )
            recomputed = compute_entry_hash(entry.to_dict())
            if recomputed != entry.entry_hash:
                raise TransparencyRegistryError(
                    f"{context}.entry_hash does not match its contents: entry has been altered"
                )
            expected_prev = entry.entry_hash

    @property
    def head_hash(self) -> str:
        return self.entries[-1].entry_hash

    def summary(self) -> Dict[str, Any]:
        return {
            "registry_id": self.registry_id,
            "version": self.version,
            "status": self.status,
            "steward": self.steward,
            "entry_count": len(self.entries),
            "first_event_date": self.entries[0].event_date,
            "last_event_date": self.entries[-1].event_date,
            "head_hash": self.head_hash,
            "chain_valid": True,
        }


def build_entry(
    *,
    seq: int,
    event_date: str,
    recorded_date: str,
    entry_type: str,
    claim: str,
    evidence: Dict[str, Any],
    prev_hash: str,
) -> Dict[str, Any]:
    """Assemble a new entry dict with its hash computed. For appends only:
    existing entries are never rebuilt or rehashed."""
    entry: Dict[str, Any] = {
        "seq": seq,
        "event_date": event_date,
        "recorded_date": recorded_date,
        "type": entry_type,
        "claim": claim,
        "evidence": evidence,
        "prev_hash": prev_hash,
    }
    entry["entry_hash"] = compute_entry_hash(entry)
    return entry


def load_registry(path: str | Path) -> TransparencyRegistry:
    """Load a transparency registry JSON file and verify its chain."""
    with open(path, "r", encoding="utf-8") as f:
        payload = json.load(f)
    return TransparencyRegistry.from_dict(payload)


def verify_registry(path: str | Path) -> Dict[str, Any]:
    """Load, verify, and summarize a registry file. Raises on any problem."""
    return load_registry(path).summary()
