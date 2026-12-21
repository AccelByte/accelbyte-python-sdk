# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .revokecurrency_model import RevokeCurrency
from .revokeentitlement_model import RevokeEntitlement
from .revokeitem_model import RevokeItem


@dataclass(kw_only=True)
class RevokeEntry:
    """A single revocation entry specifying what to revoke."""

    currency: RevokeCurrency | None = None
    """Currency to revoke from the user's wallet."""
    entitlement: RevokeEntitlement | None = None
    """Entitlement to revoke from the user."""
    item: RevokeItem | None = None
    """Item to revoke from the user."""
    quantity: int | None = None
    """Revoke quantity"""
    type_: str | None = None
    """Revoke entry type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeEntry":
        return cls(
            currency=RevokeCurrency.from_dict(d["currency"])
            if d.get("currency")
            else None,
            entitlement=RevokeEntitlement.from_dict(d["entitlement"])
            if d.get("entitlement")
            else None,
            item=RevokeItem.from_dict(d["item"]) if d.get("item") else None,
            quantity=d.get("quantity"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.entitlement is not None:
            out["entitlement"] = self.entitlement.to_dict()
        if self.item is not None:
            out["item"] = self.item.to_dict()
        if self.quantity is not None:
            out["quantity"] = self.quantity
        if self.type_ is not None:
            out["type"] = self.type_
        return out
