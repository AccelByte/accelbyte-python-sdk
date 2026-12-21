# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TimedOwnership:
    """Ownership record with a time limit on the entitlement."""

    end_date: str | None = None
    """Date when ownership expires. Format: ISO 8601."""
    owned: bool
    """Ownership"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TimedOwnership":
        return cls(
            end_date=d.get("endDate"),
            owned=d.get("owned"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.owned is not None:
            out["owned"] = self.owned
        return out
