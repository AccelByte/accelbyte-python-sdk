# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonsimpleuserplatforminfo_model import (
    AccountcommonSimpleUserPlatformInfo,
)


@dataclass(kw_only=True)
class AccountcommonDistinctLinkedPlatform:
    """Linked platform details for a user, including link status and identity."""

    details: list[AccountcommonSimpleUserPlatformInfo] | None = None
    """List of linked platform user details."""
    linked_at: str
    """Platform linking timestamp, in ISO 8601 (RFC 3339) format."""
    logo_url: str | None = None
    """URL of the platform logo image."""
    platform_display_name: str | None = None
    """Human-readable name of the platform."""
    platform_group: str
    """Group identifier for the platform."""
    platform_name: str
    """Internal identifier of the platform."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    status: str
    """Link status of the platform account. Valid values: LINKED, RESTRICTIVELY_UNLINKED, UNLINKED, ALL."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonDistinctLinkedPlatform":
        return cls(
            details=[
                AccountcommonSimpleUserPlatformInfo.from_dict(x)
                for x in d.get("details") or []
            ],
            linked_at=d.get("linkedAt"),
            logo_url=d.get("logoURL"),
            platform_display_name=d.get("platformDisplayName"),
            platform_group=d.get("platformGroup"),
            platform_name=d.get("platformName"),
            platform_user_id=d.get("platformUserId"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.details is not None:
            out["details"] = [x.to_dict() for x in self.details]
        if self.linked_at is not None:
            out["linkedAt"] = self.linked_at
        if self.logo_url is not None:
            out["logoURL"] = self.logo_url
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_group is not None:
            out["platformGroup"] = self.platform_group
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.status is not None:
            out["status"] = self.status
        return out
