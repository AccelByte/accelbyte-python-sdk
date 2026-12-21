# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelPlatformTokenRefreshResponse:
    """Refreshed platform token data including user profile details from the third-party platform."""

    avatar_url: str | None = None
    """Avatar URL from the linked platform account."""
    country: str | None = None
    """ISO 3166-1 alpha-2 country code from the platform account."""
    display_name: str | None = None
    """Display name from the linked platform account."""
    platform_token_expires_at: int | None = None
    """Unix timestamp when the platform token expires."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelPlatformTokenRefreshResponse":
        return cls(
            avatar_url=d.get("avatarUrl"),
            country=d.get("country"),
            display_name=d.get("displayName"),
            platform_token_expires_at=d.get("platformTokenExpiresAt"),
            platform_user_id=d.get("platformUserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.avatar_url is not None:
            out["avatarUrl"] = self.avatar_url
        if self.country is not None:
            out["country"] = self.country
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.platform_token_expires_at is not None:
            out["platformTokenExpiresAt"] = self.platform_token_expires_at
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        return out
