# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RevokeUseCountRequest:
    """Request to revoke use counts from a consumable entitlement."""

    reason: str | None = None
    """Reason for revoking the use counts."""
    use_count: int | None = None
    """Number of uses to revoke."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeUseCountRequest":
        return cls(
            reason=d.get("reason"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reason is not None:
            out["reason"] = self.reason
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
