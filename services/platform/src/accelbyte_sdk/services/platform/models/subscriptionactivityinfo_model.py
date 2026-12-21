# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SubscriptionActivityInfo:
    """Record of a subscription lifecycle event, capturing the operator and timestamps."""

    action: str
    """Subscription action"""
    charged_cycles: int
    """Subscription already charged cycle"""
    created_at: str
    """Timestamp when the activity record was created. Format: ISO 8601."""
    current_cycle: int
    """Subscription current cycle number"""
    grant_days: int | None = None
    """Subscription grant days, negative indicates decrease"""
    in_fixed_cycle_trial: bool | None = None
    """Subscription in fixed cycle trial or not"""
    in_fixed_free_days: bool | None = None
    """Subscription in fixed free days or not"""
    namespace: str
    """Subscription namespace"""
    operator: str
    """User or system that performed the subscription action."""
    reason: str | None = None
    """Subscription action reason"""
    subscribed_by: str
    """Subscription subscribed by"""
    subscription_id: str
    """Unique identifier for the subscription."""
    trialed_cycles: int | None = None
    """Subscription already trialed cycles if exist"""
    updated_at: str
    """Timestamp when the activity record was last updated. Format: ISO 8601."""
    user_id: str
    """Subscription user id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SubscriptionActivityInfo":
        return cls(
            action=d.get("action"),
            charged_cycles=d.get("chargedCycles"),
            created_at=d.get("createdAt"),
            current_cycle=d.get("currentCycle"),
            grant_days=d.get("grantDays"),
            in_fixed_cycle_trial=d.get("inFixedCycleTrial"),
            in_fixed_free_days=d.get("inFixedFreeDays"),
            namespace=d.get("namespace"),
            operator=d.get("operator"),
            reason=d.get("reason"),
            subscribed_by=d.get("subscribedBy"),
            subscription_id=d.get("subscriptionId"),
            trialed_cycles=d.get("trialedCycles"),
            updated_at=d.get("updatedAt"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.charged_cycles is not None:
            out["chargedCycles"] = self.charged_cycles
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.current_cycle is not None:
            out["currentCycle"] = self.current_cycle
        if self.grant_days is not None:
            out["grantDays"] = self.grant_days
        if self.in_fixed_cycle_trial is not None:
            out["inFixedCycleTrial"] = self.in_fixed_cycle_trial
        if self.in_fixed_free_days is not None:
            out["inFixedFreeDays"] = self.in_fixed_free_days
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.operator is not None:
            out["operator"] = self.operator
        if self.reason is not None:
            out["reason"] = self.reason
        if self.subscribed_by is not None:
            out["subscribedBy"] = self.subscribed_by
        if self.subscription_id is not None:
            out["subscriptionId"] = self.subscription_id
        if self.trialed_cycles is not None:
            out["trialedCycles"] = self.trialed_cycles
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
