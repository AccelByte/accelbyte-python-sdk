# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapimoderationruleactionsresponse_model import (
    RestapiModerationRuleActionsResponse,
)


@dataclass(kw_only=True)
class RestapiModerationRuleResponse:
    """Moderation rule configuration including category, reason, threshold, and action settings."""

    action: str | None = None
    """GOING TO DEPRECATE, PLEASE DO NOT USE, for replacement use the 'actions' field"""
    actions: RestapiModerationRuleActionsResponse
    """Action configurations for moderation rule"""
    active: bool
    """Whether the moderation rule is currently active."""
    category: str
    """Report category that triggers the rule. Valid values: CHAT, EXTENSION, UGC, USER."""
    created_at: str
    """Creation timestamp for the moderation rule. Format: ISO 8601 (RFC 3339)."""
    extension_category: str | None = None
    """Report extension category for custom service sub-categories."""
    id_: str
    """Unique identifier for the moderation rule."""
    namespace: str
    """Namespace the moderation rule belongs to."""
    reason: str
    """Report reason that triggers the rule."""
    threshold: int
    """Number of reports required to trigger the rule."""
    updated_at: str | None = None
    """Timestamp when the moderation rule was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiModerationRuleResponse":
        return cls(
            action=d.get("action"),
            actions=RestapiModerationRuleActionsResponse.from_dict(d["actions"])
            if d.get("actions")
            else None,
            active=d.get("active"),
            category=d.get("category"),
            created_at=d.get("createdAt"),
            extension_category=d.get("extensionCategory"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            reason=d.get("reason"),
            threshold=d.get("threshold"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.actions is not None:
            out["actions"] = self.actions.to_dict()
        if self.active is not None:
            out["active"] = self.active
        if self.category is not None:
            out["category"] = self.category
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.reason is not None:
            out["reason"] = self.reason
        if self.threshold is not None:
            out["threshold"] = self.threshold
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
