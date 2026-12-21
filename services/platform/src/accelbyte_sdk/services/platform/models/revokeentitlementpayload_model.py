# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RevokeEntitlementPayload:
    """Payload specifying an entitlement to revoke and the quantity."""

    count: int | None = None
    """Number of uses or quantity to revoke."""
    entitlement_id: str
    """Unique identifier of the entitlement to revoke."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeEntitlementPayload":
        return cls(
            count=d.get("count"),
            entitlement_id=d.get("entitlementId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count is not None:
            out["count"] = self.count
        if self.entitlement_id is not None:
            out["entitlementId"] = self.entitlement_id
        return out
