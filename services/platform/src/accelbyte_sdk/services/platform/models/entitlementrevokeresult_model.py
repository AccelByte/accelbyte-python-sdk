# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EntitlementRevokeResult:
    """Result of an entitlement revocation, including status and reason."""

    entitlement_id: str | None = None
    """Unique identifier for the revoked entitlement."""
    reason: str | None = None
    """Reason for the revocation."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementRevokeResult":
        return cls(
            entitlement_id=d.get("entitlementId"),
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
