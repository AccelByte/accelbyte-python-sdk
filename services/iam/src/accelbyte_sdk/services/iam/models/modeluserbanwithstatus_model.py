# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonbannedby_model import AccountcommonBannedBy


@dataclass(kw_only=True)
class ModelUserBanWithStatus:
    """Ban record for a user with current active status."""

    active: bool
    """Whether the ban is currently in effect."""
    ban: str
    """Ban type identifier."""
    ban_id: str
    """Ban record ID."""
    banned_by: AccountcommonBannedBy
    comment: str
    """Internal note explaining the reason for the ban."""
    created_at: str
    """Ban creation timestamp, in ISO 8601 (RFC 3339) format."""
    disabled_date: str
    """Ban disable timestamp, in ISO 8601 (RFC 3339) format."""
    enabled: bool
    """Whether the ban record is active."""
    end_date: str
    """Timestamp when the ban expires. Format: ISO 8601 (RFC 3339)."""
    namespace: str
    """Namespace the ban applies to."""
    reason: str
    """Ban reason shown to the user."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserBanWithStatus":
        return cls(
            active=d.get("active"),
            ban=d.get("ban"),
            ban_id=d.get("banId"),
            banned_by=AccountcommonBannedBy.from_dict(d["bannedBy"])
            if d.get("bannedBy")
            else None,
            comment=d.get("comment"),
            created_at=d.get("createdAt"),
            disabled_date=d.get("disabledDate"),
            enabled=d.get("enabled"),
            end_date=d.get("endDate"),
            namespace=d.get("namespace"),
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.ban is not None:
            out["ban"] = self.ban
        if self.ban_id is not None:
            out["banId"] = self.ban_id
        if self.banned_by is not None:
            out["bannedBy"] = self.banned_by.to_dict()
        if self.comment is not None:
            out["comment"] = self.comment
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.disabled_date is not None:
            out["disabledDate"] = self.disabled_date
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
