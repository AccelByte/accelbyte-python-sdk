# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillmentactionhistory_model import FulfillmentActionHistory
from .fulfillmentitem_model import FulfillmentItem
from .fulfillmentstateinfo_model import FulfillmentStateInfo


@dataclass(kw_only=True)
class FulfillmentInfo:
    """Detailed state information for a fulfillment, including items, actions, and transaction details."""

    actions: list[FulfillmentActionHistory] | None = None
    """Actions history"""
    created_at: str
    """Timestamp when the fulfillment was created. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for the fulfillment."""
    items: list[FulfillmentItem] | None = None
    """Items should do fulfillment"""
    namespace: str
    """Game namespace"""
    payload_json: str | None = None
    """Original fulfillment request JSON, for recovering an interrupted caller transaction"""
    state: str | None = None
    """Current state of the fulfillment. Valid values: FULFILLED, FULFILL_FAILED, REVOKED, REVOKE_FAILED."""
    state_info: FulfillmentStateInfo | None = None
    """Additional information about the current fulfillment state."""
    transaction_id: str | None = None
    """Unique identifier for the transaction."""
    updated_at: str
    """Timestamp when the fulfillment was last updated. Format: ISO 8601 (RFC 3339)."""
    user_id: str
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentInfo":
        return cls(
            actions=[
                FulfillmentActionHistory.from_dict(x) for x in d.get("actions") or []
            ],
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            items=[FulfillmentItem.from_dict(x) for x in d.get("items") or []],
            namespace=d.get("namespace"),
            payload_json=d.get("payloadJson"),
            state=d.get("state"),
            state_info=FulfillmentStateInfo.from_dict(d["stateInfo"])
            if d.get("stateInfo")
            else None,
            transaction_id=d.get("transactionId"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actions is not None:
            out["actions"] = [x.to_dict() for x in self.actions]
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payload_json is not None:
            out["payloadJson"] = self.payload_json
        if self.state is not None:
            out["state"] = self.state
        if self.state_info is not None:
            out["stateInfo"] = self.state_info.to_dict()
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
