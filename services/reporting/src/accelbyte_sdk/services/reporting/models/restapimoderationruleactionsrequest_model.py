# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapibanaccountactionrequest_model import RestapiBanAccountActionRequest


@dataclass(kw_only=True)
class RestapiModerationRuleActionsRequest:
    """Action configurations to apply when a moderation rule reaches its threshold."""

    auto_resolve: bool | None = None
    """Enable auto resolve ticket action"""
    ban_account: RestapiBanAccountActionRequest | None = None
    """Ban account action configuration"""
    delete_chat: bool | None = None
    """Enable delete chat action"""
    extension_action_ids: list[str] | None = None
    """Custom services moderation actions"""
    hide_content: bool | None = None
    """Enable hide content action"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiModerationRuleActionsRequest":
        return cls(
            auto_resolve=d.get("autoResolve"),
            ban_account=RestapiBanAccountActionRequest.from_dict(d["banAccount"])
            if d.get("banAccount")
            else None,
            delete_chat=d.get("deleteChat"),
            extension_action_ids=d.get("extensionActionIds", []),
            hide_content=d.get("hideContent"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_resolve is not None:
            out["autoResolve"] = self.auto_resolve
        if self.ban_account is not None:
            out["banAccount"] = self.ban_account.to_dict()
        if self.delete_chat is not None:
            out["deleteChat"] = self.delete_chat
        if self.extension_action_ids is not None:
            out["extensionActionIds"] = self.extension_action_ids
        if self.hide_content is not None:
            out["hideContent"] = self.hide_content
        return out
