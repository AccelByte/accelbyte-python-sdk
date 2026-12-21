# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamIAPConfigRequest:
    """Configuration request for Steam IAP integration, specifying the app ID and publisher authentication key."""

    app_id: str
    """Unique identifier for the Steam application."""
    app_ids: list[str] | None = None
    """appIds"""
    enable_multiple_app_ids: bool | None = None
    """enableMultipleAppIds"""
    env: str | None = None
    """Steam env, required if sync mode is inventory"""
    ext: dict[str, Any] | None = None
    """ext"""
    publisher_authentication_key: str | None = None
    """Publisher authentication key used to verify Steam IAP transactions."""
    sync_mode: str | None = None
    """Steam sync mode, default is INVENTORY"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamIAPConfigRequest":
        return cls(
            app_id=d.get("appId"),
            app_ids=d.get("appIds", []),
            enable_multiple_app_ids=d.get("enableMultipleAppIds"),
            env=d.get("env"),
            ext=d.get("ext"),
            publisher_authentication_key=d.get("publisherAuthenticationKey"),
            sync_mode=d.get("syncMode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_ids is not None:
            out["appIds"] = self.app_ids
        if self.enable_multiple_app_ids is not None:
            out["enableMultipleAppIds"] = self.enable_multiple_app_ids
        if self.env is not None:
            out["env"] = self.env
        if self.ext is not None:
            out["ext"] = self.ext
        if self.publisher_authentication_key is not None:
            out["publisherAuthenticationKey"] = self.publisher_authentication_key
        if self.sync_mode is not None:
            out["syncMode"] = self.sync_mode
        return out
