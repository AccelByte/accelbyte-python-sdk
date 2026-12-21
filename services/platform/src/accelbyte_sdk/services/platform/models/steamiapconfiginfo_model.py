# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamIAPConfigInfo:
    """Steam IAP configuration for a namespace, including app ID and publisher authentication key."""

    app_id: str | None = None
    """Steam app id"""
    app_ids: list[str] | None = None
    """the allowed steam app ids, only used when enableMultipleAppIds is true"""
    enable_multiple_app_ids: bool | None = None
    """whether this namespace serves more than one steam app"""
    env: str | None = None
    """Steam env"""
    ext: dict[str, Any] | None = None
    """arbitrary JSON metadata, returned as stored and omitted when never set. Not interpreted here and has no schema; may contain keys written by other clients, so check presence and type before reading. Example: {'appIdNames':{'480320':'Nebula Drift','570840':'Nebula Drift: Outlands'}}"""
    namespace: str
    """Game namespace."""
    publisher_authentication_key: str
    """Steam publisher authentication key"""
    sync_mode: str | None = None
    """Steam sync mode"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamIAPConfigInfo":
        return cls(
            app_id=d.get("appId"),
            app_ids=d.get("appIds", []),
            enable_multiple_app_ids=d.get("enableMultipleAppIds"),
            env=d.get("env"),
            ext=d.get("ext"),
            namespace=d.get("namespace"),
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.publisher_authentication_key is not None:
            out["publisherAuthenticationKey"] = self.publisher_authentication_key
        if self.sync_mode is not None:
            out["syncMode"] = self.sync_mode
        return out
