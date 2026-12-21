# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .resterrorresponsewithconflicteduserplatformaccounts_model import (
    RestErrorResponseWithConflictedUserPlatformAccounts,
)


@dataclass(kw_only=True)
class ModelReAuthRequest:
    client_id: str
    """OAuth client ID associated with the link request."""
    conflict_publisher_user_id: str | None = None
    """User ID of the conflicting publisher account."""
    conflict_user_linked_games: list[str] | None = None
    """Games linked to the conflicting user account."""
    current_user_linked_games: list[str] | None = None
    """Games linked to the current user account."""
    error: RestErrorResponseWithConflictedUserPlatformAccounts | None = None
    expiration: int | None = None
    """Link request lifetime in seconds."""
    namespace: str
    """Namespace the link request belongs to."""
    operation_name: str
    """Name of the linking operation."""
    payload: dict[str, Any]
    """Supplemental data for the link request."""
    platform_display_name: str | None = None
    """User display name on the third-party platform."""
    platform_id: str | None = None
    """Third-party platform identifier."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    redirect_uri: str
    """Redirect URI used after the linking flow completes."""
    refresh_token: str | None = None
    """OAuth refresh token for the linked session."""
    request_id: str
    """Unique identifier for this link request."""
    status: str
    """Current status of the link request."""
    user_id: str | None = None
    """AccelByte user ID initiating the link."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelReAuthRequest":
        return cls(
            client_id=d.get("client_id"),
            conflict_publisher_user_id=d.get("conflict_publisher_user_id"),
            conflict_user_linked_games=d.get("conflict_user_linked_games", []),
            current_user_linked_games=d.get("current_user_linked_games", []),
            error=RestErrorResponseWithConflictedUserPlatformAccounts.from_dict(
                d["error"]
            )
            if d.get("error")
            else None,
            expiration=d.get("expiration"),
            namespace=d.get("namespace"),
            operation_name=d.get("operation_name"),
            payload=d.get("payload"),
            platform_display_name=d.get("platformDisplayName"),
            platform_id=d.get("platformID"),
            platform_user_id=d.get("platform_user_id"),
            redirect_uri=d.get("redirect_uri"),
            refresh_token=d.get("refreshToken"),
            request_id=d.get("request_id"),
            status=d.get("status"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["client_id"] = self.client_id
        if self.conflict_publisher_user_id is not None:
            out["conflict_publisher_user_id"] = self.conflict_publisher_user_id
        if self.conflict_user_linked_games is not None:
            out["conflict_user_linked_games"] = self.conflict_user_linked_games
        if self.current_user_linked_games is not None:
            out["current_user_linked_games"] = self.current_user_linked_games
        if self.error is not None:
            out["error"] = self.error.to_dict()
        if self.expiration is not None:
            out["expiration"] = self.expiration
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.operation_name is not None:
            out["operation_name"] = self.operation_name
        if self.payload is not None:
            out["payload"] = self.payload
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_id is not None:
            out["platformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["platform_user_id"] = self.platform_user_id
        if self.redirect_uri is not None:
            out["redirect_uri"] = self.redirect_uri
        if self.refresh_token is not None:
            out["refreshToken"] = self.refresh_token
        if self.request_id is not None:
            out["request_id"] = self.request_id
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
