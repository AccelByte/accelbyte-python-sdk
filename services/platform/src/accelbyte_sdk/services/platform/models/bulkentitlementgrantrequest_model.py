# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .entitlementgrant_model import EntitlementGrant


@dataclass(kw_only=True)
class BulkEntitlementGrantRequest:
    """A DTO object for granting entitlement in bulk"""

    entitlement_grant_list: list[EntitlementGrant] | None = None
    """List of entitlement grants to apply to all specified users."""
    user_ids: list[str] | None = None
    """List of AccelByte user IDs to receive the entitlements."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkEntitlementGrantRequest":
        return cls(
            entitlement_grant_list=[
                EntitlementGrant.from_dict(x)
                for x in d.get("entitlementGrantList") or []
            ],
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.entitlement_grant_list is not None:
            out["entitlementGrantList"] = [
                x.to_dict() for x in self.entitlement_grant_list
            ]
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
