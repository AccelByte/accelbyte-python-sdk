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
class ModelLinkRequestResponse:
    client_id: str
    conflict_publisher_user_id: str | None = None
    conflict_user_linked_games: list[str] | None = None
    current_user_linked_games: list[str] | None = None
    error: RestErrorResponseWithConflictedUserPlatformAccounts | None = None
    expiration: int | None = None
    namespace: str
    payload: dict[str, Any]
    platform_display_name: str | None = None
    platform_id: str | None = None
    platform_user_id: str | None = None
    redirect_uri: str
    request_id: str
    status: str
    """Enum: SUCCESS, PENDING, FAILED"""
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelLinkRequestResponse":
        return cls(
            client_id=d.get("clientId"),
            conflict_publisher_user_id=d.get("conflictPublisherUserId"),
            conflict_user_linked_games=d.get("conflictUserLinkedGames", []),
            current_user_linked_games=d.get("currentUserLinkedGames", []),
            error=RestErrorResponseWithConflictedUserPlatformAccounts.from_dict(
                d["error"]
            )
            if d.get("error")
            else None,
            expiration=d.get("expiration"),
            namespace=d.get("namespace"),
            payload=d.get("payload"),
            platform_display_name=d.get("platformDisplayName"),
            platform_id=d.get("platformId"),
            platform_user_id=d.get("platformUserId"),
            redirect_uri=d.get("redirectUri"),
            request_id=d.get("requestId"),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.conflict_publisher_user_id is not None:
            out["conflictPublisherUserId"] = self.conflict_publisher_user_id
        if self.conflict_user_linked_games is not None:
            out["conflictUserLinkedGames"] = self.conflict_user_linked_games
        if self.current_user_linked_games is not None:
            out["currentUserLinkedGames"] = self.current_user_linked_games
        if self.error is not None:
            out["error"] = self.error.to_dict()
        if self.expiration is not None:
            out["expiration"] = self.expiration
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payload is not None:
            out["payload"] = self.payload
        if self.platform_display_name is not None:
            out["platformDisplayName"] = self.platform_display_name
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_user_id is not None:
            out["platformUserId"] = self.platform_user_id
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
