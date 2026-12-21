# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .creditrevocation_model import CreditRevocation
from .entitlementrevocation_model import EntitlementRevocation
from .itemrevocation_model import ItemRevocation
from .fulfillmentitem_model import FulfillmentItem
from .fulfillmentstateinfo_model import FulfillmentStateInfo


@dataclass(kw_only=True)
class RevokeFulfillmentV2Result:
    """Result of revoking a fulfillment transaction."""

    credit_revocations: list[CreditRevocation] | None = None
    """List of wallet credit revocations."""
    entitlement_revocations: list[EntitlementRevocation] | None = None
    """List of entitlement revocations."""
    id_: str
    """Revocation history id"""
    item_revocations: list[ItemRevocation] | None = None
    """List of item revocations."""
    items: list[FulfillmentItem]
    """Item"""
    namespace: str
    """Game namespace."""
    state: str
    """Current state of the revocation."""
    state_info: FulfillmentStateInfo
    """Additional information about the revocation state."""
    transaction_id: str
    """Unique identifier of the transaction under revocation."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevokeFulfillmentV2Result":
        return cls(
            credit_revocations=[
                CreditRevocation.from_dict(x) for x in d.get("creditRevocations") or []
            ],
            entitlement_revocations=[
                EntitlementRevocation.from_dict(x)
                for x in d.get("entitlementRevocations") or []
            ],
            id_=d.get("id"),
            item_revocations=[
                ItemRevocation.from_dict(x) for x in d.get("itemRevocations") or []
            ],
            items=[FulfillmentItem.from_dict(x) for x in d.get("items") or []],
            namespace=d.get("namespace"),
            state=d.get("state"),
            state_info=FulfillmentStateInfo.from_dict(d["stateInfo"])
            if d.get("stateInfo")
            else None,
            transaction_id=d.get("transactionId"),
            user_id=d.get("userId"),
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
        if self.item_revocations is not None:
            out["itemRevocations"] = [x.to_dict() for x in self.item_revocations]
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.state is not None:
            out["state"] = self.state
        if self.state_info is not None:
            out["stateInfo"] = self.state_info.to_dict()
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
