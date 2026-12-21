# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFailedBanUnbanUser:
    """Failed ban or unban operation entry."""

    reason: str
    """Reason the ban or unban operation failed."""
    user_id: str
    """AccelByte user ID of the failed operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFailedBanUnbanUser":
        return cls(
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
