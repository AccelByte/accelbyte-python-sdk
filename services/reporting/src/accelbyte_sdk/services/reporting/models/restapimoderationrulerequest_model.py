# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapimoderationruleactionsrequest_model import (
    RestapiModerationRuleActionsRequest,
)


@dataclass(kw_only=True)
class RestapiModerationRuleRequest:
    """Request to create or update an auto-moderation rule, specifying the category, reason, threshold, and actions to take."""

    action: str | None = None
    """GOING TO DEPRECATE, PLEASE DO NOT USE, for replacement use the 'actions' field"""
    actions: RestapiModerationRuleActionsRequest | None = None
    """Action configurations for moderation rule"""
    active: bool
    """Status of this rule"""
    category: str
    """Report category, must select from predefined list."""
    extension_category: str | None = None
    """Report extension category, consisting of custom services sub-category (e.g. salesItem, challenge, etc.)."""
    reason: str
    """Reason of report, can select from predefined list, max 128 chars."""
    threshold: int
    """The threshold to trigger auto moderation"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiModerationRuleRequest":
        return cls(
            action=d.get("action"),
            actions=RestapiModerationRuleActionsRequest.from_dict(d["actions"])
            if d.get("actions")
            else None,
            active=d.get("active"),
            category=d.get("category"),
            extension_category=d.get("extensionCategory"),
            reason=d.get("reason"),
            threshold=d.get("threshold"),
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
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.reason is not None:
            out["reason"] = self.reason
        if self.threshold is not None:
            out["threshold"] = self.threshold
        return out
