# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelNativeFriendRequest:
    """Request to sync native platform friends with AccelByte friends."""

    is_login: bool
    """Whether the sync runs at login."""
    platform_id: str
    """Third-party platform identifier."""
    platform_token: str | None = None
    """Access token from the native platform used to retrieve the friend list."""
    psn_env: str | None = None
    """PlayStation Network environment. Required for PSN platforms; use prod for production or np for the test environment."""
    sync_deleted_friend: bool | None = None
    """Whether to remove AccelByte friends who are no longer friends on the native platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelNativeFriendRequest":
        return cls(
            is_login=d.get("isLogin"),
            platform_id=d.get("platformId"),
            platform_token=d.get("platformToken"),
            psn_env=d.get("psnEnv"),
            sync_deleted_friend=d.get("syncDeletedFriend"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_login is not None:
            out["isLogin"] = self.is_login
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.platform_token is not None:
            out["platformToken"] = self.platform_token
        if self.psn_env is not None:
            out["psnEnv"] = self.psn_env
        if self.sync_deleted_friend is not None:
            out["syncDeletedFriend"] = self.sync_deleted_friend
        return out
