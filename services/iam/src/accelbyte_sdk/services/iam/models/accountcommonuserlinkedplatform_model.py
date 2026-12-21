# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonUserLinkedPlatform:
    """Linked platform account details for a user."""

    account_group: str
    """Account group the linked platform belongs to."""
    display_name: str | None = None
    """Display name on the linked platform."""
    email_address: str | None = None
    """Email address on the linked platform."""
    linked_at: str
    """Platform linking timestamp, in ISO 8601 (RFC 3339) format."""
    namespace: str
    """Namespace the linked account belongs to."""
    origin_namespace: str
    """Original namespace of the account."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    user_id: str
    """AccelByte user ID."""
    xuid: str | None = None
    """Xbox user identifier for the linked Xbox account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonUserLinkedPlatform":
        return cls(
            account_group=d.get("accountGroup"),
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            linked_at=d.get("linkedAt"),
            namespace=d.get("namespace"),
            origin_namespace=d.get("originNamespace"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            user_id=d.get("userId"),
            xuid=d.get("xuid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.account_group is not None:
            out["accountGroup"] = self.account_group
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.linked_at is not None:
            out["linkedAt"] = self.linked_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.origin_namespace is not None:
            out["originNamespace"] = self.origin_namespace
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.xuid is not None:
            out["xuid"] = self.xuid
        return out
