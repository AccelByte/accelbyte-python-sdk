# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementgrant_model import EntitlementGrant


@dataclass(kw_only=True)
class EntitlementGrantResult:
    """Result of an entitlement grant operation, listing the granted entitlements and reason."""

    entitlement_grants: EntitlementGrant | None = None
    reason: str | None = None
    """Reason for the grant operation."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EntitlementGrantResult":
        return cls(
            entitlement_grants=EntitlementGrant.from_dict(d["entitlementGrants"])
            if d.get("entitlementGrants")
            else None,
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_grants is not None:
            out["entitlementGrants"] = self.entitlement_grants.to_dict()
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
