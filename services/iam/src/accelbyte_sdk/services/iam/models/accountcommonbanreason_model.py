# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonBanReason:
    """Ban reason entry with code and human-readable text."""

    description: str
    """Human-readable explanation of the ban reason."""
    reason: str
    """Ban reason code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonBanReason":
        return cls(
            description=d.get("description"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.reason is not None:
            out["reason"] = self.reason
        return out
