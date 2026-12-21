# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .actionrequest_model import ActionRequest


@dataclass(kw_only=True)
class TradeChainedActionCommitRequest:
    """Represents the request to commit a chained trade action."""

    actions: list[ActionRequest] | None = None
    """List of actions to execute as part of the chained trade transaction."""
    metadata: dict[str, Any] | None = None
    """Additional metadata to attach to the trade transaction."""
    need_pre_check: bool | None = None
    """Whether to perform a pre-check validation before committing the transaction."""
    transaction_id: str | None = None
    """Unique identifier for the transaction."""
    type_: str | None = None
    """Type of the chained trade action."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TradeChainedActionCommitRequest":
        return cls(
            actions=[ActionRequest.from_dict(x) for x in d.get("actions") or []],
            metadata=d.get("metadata"),
            need_pre_check=d.get("needPreCheck"),
            transaction_id=d.get("transactionId"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actions is not None:
            out["actions"] = [x.to_dict() for x in self.actions]
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.need_pre_check is not None:
            out["needPreCheck"] = self.need_pre_check
        if self.transaction_id is not None:
            out["transactionId"] = self.transaction_id
        if self.type_ is not None:
            out["type"] = self.type_
        return out
