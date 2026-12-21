# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BloomFilterJSON:
    """Bloom filter parameters for probabilistic set membership testing."""

    bits: list[int]
    """Bit array encoding the Bloom filter state."""
    k: int
    """Number of hash functions used by the filter."""
    m: int
    """Total number of bits in the filter."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BloomFilterJSON":
        return cls(
            bits=d.get("bits", []),
            k=d.get("k"),
            m=d.get("m"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bits is not None:
            out["bits"] = self.bits
        if self.k is not None:
            out["k"] = self.k
        if self.m is not None:
            out["m"] = self.m
        return out
