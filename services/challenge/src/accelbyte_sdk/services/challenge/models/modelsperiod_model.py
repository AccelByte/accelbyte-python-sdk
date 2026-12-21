# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPeriod:
    """A rotation period slot within a challenge schedule."""

    end_time: str
    """End of the rotation period. Format: ISO 8601 (RFC 3339)."""
    slot: int
    """Slot index of this period within the challenge's rotation sequence."""
    start_time: str
    """Start of the rotation period. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPeriod":
        return cls(
            end_time=d.get("endTime"),
            slot=d.get("slot"),
            start_time=d.get("startTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end_time is not None:
            out["endTime"] = self.end_time
        if self.slot is not None:
            out["slot"] = self.slot
        if self.start_time is not None:
            out["startTime"] = self.start_time
        return out
