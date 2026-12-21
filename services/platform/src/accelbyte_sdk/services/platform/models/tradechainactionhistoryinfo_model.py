# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .action_model import Action


@dataclass(kw_only=True)
class TradeChainActionHistoryInfo:
    """Historical record of a chained trade action transaction."""

    actions: list[Action] | None = None
    """Chained actions"""
    metadata: dict[str, Any] | None = None
    """Additional metadata attached to the trade action."""
    namespace: str | None = None
    """Game namespace."""
    status: str | None = None
    """Status of the whole chained actions"""
    status_reason: str | None = None
    """Failed reason"""
    transaction_id: str | None = None
    """Transaction Id provided by submitter"""
    type_: str | None = None
    """Type defined by submitted"""
    user_ids: list[str] | None = None
    """User Ids involved"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TradeChainActionHistoryInfo":
        return cls(
            actions=[Action.from_dict(x) for x in d.get("actions") or []],
            metadata=d.get("metadata"),
            namespace=d.get("namespace"),
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            transaction_id=d.get("transactionId"),
            type_=d.get("type"),
            user_ids=d.get("userIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actions is not None:
            out["actions"] = [x.to_dict() for x in self.actions]
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.user_ids is not None:
            out["userIds"] = self.user_ids
        return out
