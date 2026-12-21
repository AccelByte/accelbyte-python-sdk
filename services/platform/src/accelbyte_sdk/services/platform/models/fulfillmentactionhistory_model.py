# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulfillmentActionHistory:
    """History record of a fulfillment action, including the action type, state, and related history IDs."""

    action: str | None = None
    """Type of fulfillment action. Valid values: FULFILLMENT, REVOKE_FULFILLMENT."""
    created_at: str | None = None
    """Timestamp when the action was recorded. Format: ISO 8601 (RFC 3339)."""
    fulfillment_history_id: str | None = None
    """Unique identifier for the related fulfillment history record."""
    revocation_history_id: str | None = None
    """Unique identifier for the related revocation history record."""
    state: str | None = None
    """State of the fulfillment action. Valid values: FULFILLED, FULFILL_FAILED, REVOKED, REVOKE_FAILED."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentActionHistory":
        return cls(
            action=d.get("action"),
            created_at=d.get("createdAt"),
            fulfillment_history_id=d.get("fulfillmentHistoryId"),
            revocation_history_id=d.get("revocationHistoryId"),
            state=d.get("state"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.fulfillment_history_id is not None:
            out["fulfillmentHistoryId"] = self.fulfillment_history_id
        if self.revocation_history_id is not None:
            out["revocationHistoryId"] = self.revocation_history_id
        if self.state is not None:
            out["state"] = self.state
        return out
