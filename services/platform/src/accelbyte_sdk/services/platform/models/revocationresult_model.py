# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrevocation_model import CreditRevocation
from .entitlementrevocation_model import EntitlementRevocation
from .itemrevocation_model import ItemRevocation


@dataclass(kw_only=True)
class RevocationResult:
    """Result of a revocation operation."""

    credit_revocations: list[CreditRevocation] | None = None
    """List of wallet credit revocations."""
    entitlement_revocations: list[EntitlementRevocation] | None = None
    """List of entitlement revocations."""
    id_: str
    """Revocation history id"""
    is_replayed: bool | None = None
    """True if request id is already processed and return the existing result"""
    item_revocations: list[ItemRevocation] | None = None
    """List of item revocations."""
    request_id: str | None = None
    """Revocation request id"""
    status: str
    """Revocation status"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationResult":
        return cls(
            credit_revocations=[
                CreditRevocation.from_dict(x) for x in d.get("creditRevocations") or []
            ],
            entitlement_revocations=[
                EntitlementRevocation.from_dict(x)
                for x in d.get("entitlementRevocations") or []
            ],
            id_=d.get("id"),
            is_replayed=d.get("isReplayed"),
            item_revocations=[
                ItemRevocation.from_dict(x) for x in d.get("itemRevocations") or []
            ],
            request_id=d.get("requestId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.credit_revocations is not None:
            out["creditRevocations"] = [x.to_dict() for x in self.credit_revocations]
        if self.entitlement_revocations is not None:
            out["entitlementRevocations"] = [
                x.to_dict() for x in self.entitlement_revocations
            ]
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_replayed is not None:
            out["isReplayed"] = self.is_replayed
        if self.item_revocations is not None:
            out["itemRevocations"] = [x.to_dict() for x in self.item_revocations]
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.status is not None:
            out["status"] = self.status
        return out
