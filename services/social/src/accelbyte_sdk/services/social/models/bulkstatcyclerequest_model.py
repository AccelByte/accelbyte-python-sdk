# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkStatCycleRequest:
    """Request body for retrieving stat cycles in bulk."""

    cycle_ids: list[str]
    """List of unique stat cycle IDs to retrieve."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatCycleRequest":
        return cls(
            cycle_ids=d.get("cycleIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cycle_ids is not None:
            out["cycleIds"] = self.cycle_ids
        return out
