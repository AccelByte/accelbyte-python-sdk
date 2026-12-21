# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonPlatformUserInformation:
    """User information for a linked third-party platform account."""

    display_name: str | None = None
    """Display name on the linked platform."""
    email_address: str | None = None
    """Email address associated with the platform account."""
    linked_at: str
    """Platform linking timestamp, in ISO 8601 (RFC 3339) format."""
    namespace: str
    """Namespace the linked platform account belongs to."""
    platform_id: str
    """Third-party platform identifier."""
    platform_user_id: str
    """User identifier on the third-party platform."""
    xbox_user_id: str | None = None
    """Xbox user identifier on the linked platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonPlatformUserInformation":
        return cls(
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            linked_at=d.get("linkedAt"),
            namespace=d.get("namespace"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            xbox_user_id=d.get("xboxUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.linked_at is not None:
            out["linkedAt"] = self.linked_at
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.xbox_user_id is not None:
            out["xboxUserId"] = self.xbox_user_id
        return out
