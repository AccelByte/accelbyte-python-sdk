# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFailedGrant:
    ambiguous: bool
    """True for a statistic grant that was sent and whose outcome is unknown: a regrant needs confirmAmbiguous."""
    attempts: int
    """Number of grant attempts."""
    challenge_code: str
    """Challenge of the reward."""
    failure_reason: str | None = None
    """Stable reason code of the last failure: ITEM_NOT_FOUND, INVALID_ITEM, PLATFORM_ERROR, STATISTIC_ERROR."""
    goal_code: str
    """Goal of the reward."""
    id_: str
    """Unique identifier of the reward."""
    item_id: str
    """Item SKU (entitlement) or stat code (statistic)."""
    last_error: str | None = None
    """Last error text with URLs and credentials removed, size capped. Admin view only."""
    next_retry_at: str
    """Next automatic retry (RFC 3339). Null for a permanent failure."""
    qty: float
    """Quantity of the reward item."""
    status: str
    """Always GRANT_FAILED in this list."""
    type_: str
    """Reward item type. Valid values: STATISTIC, ENTITLEMENT."""
    user_id: str
    """User the reward belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFailedGrant":
        return cls(
            ambiguous=d.get("ambiguous"),
            attempts=d.get("attempts"),
            challenge_code=d.get("challengeCode"),
            failure_reason=d.get("failureReason"),
            goal_code=d.get("goalCode"),
            id_=d.get("id"),
            item_id=d.get("itemId"),
            last_error=d.get("lastError"),
            next_retry_at=d.get("nextRetryAt"),
            qty=d.get("qty"),
            status=d.get("status"),
            type_=d.get("type"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ambiguous is not None:
            out["ambiguous"] = self.ambiguous
        if self.attempts is not None:
            out["attempts"] = self.attempts
        if self.challenge_code is not None:
            out["challengeCode"] = self.challenge_code
        if self.failure_reason is not None:
            out["failureReason"] = self.failure_reason
        if self.goal_code is not None:
            out["goalCode"] = self.goal_code
        if self.id_ is not None:
            out["id"] = self.id_
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.last_error is not None:
            out["lastError"] = self.last_error
        if self.next_retry_at is not None:
            out["nextRetryAt"] = self.next_retry_at
        if self.qty is not None:
            out["qty"] = self.qty
        if self.status is not None:
            out["status"] = self.status
        if self.type_ is not None:
            out["type"] = self.type_
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
