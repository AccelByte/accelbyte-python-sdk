# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelTokenThirdPartyResponse:
    """Third-party platform token information associated with the authenticated user."""

    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    platform_token: str
    """Access token issued by the third-party platform."""
    platform_token_expires_at: int | None = None
    """Unix timestamp when the platform token expires."""
    sand_box_id: str | None = None
    """Sandbox identifier for the platform account, if applicable."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelTokenThirdPartyResponse":
        return cls(
            platform_user_id=d.get("platformUserId"),
            platform_token=d.get("platform_token"),
            platform_token_expires_at=d.get("platform_token_expires_at"),
            sand_box_id=d.get("sand_box_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.platform_token is not None:
            out["platform_token"] = self.platform_token
        if self.platform_token_expires_at is not None:
            out["platform_token_expires_at"] = self.platform_token_expires_at
        if self.sand_box_id is not None:
            out["sand_box_id"] = self.sand_box_id
        return out
