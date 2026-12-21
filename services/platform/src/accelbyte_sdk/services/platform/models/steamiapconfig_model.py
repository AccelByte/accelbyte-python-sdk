# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamIAPConfig:
    """Steam IAP configuration for a namespace."""

    app_id: str | None = None
    """Steam application ID."""
    app_ids: list[str] | None = None
    created_at: str | None = None
    """Timestamp when the configuration was created. Format: ISO 8601 (RFC 3339)."""
    effective_app_ids: list[str] | None = None
    enable_multiple_app_ids: bool | None = None
    env: str | None = None
    """Steam environment. Valid values: LIVE, SANDBOX."""
    ext: dict[str, Any] | None = None
    namespace: str | None = None
    """Game namespace."""
    publisher_authentication_key: str | None = None
    """Steam publisher authentication key for validating IAP transactions."""
    rvn: int | None = None
    """Record version number for optimistic concurrency control."""
    sync_mode: str | None = None
    """Sync mode for Steam IAP. Valid values: INVENTORY, TRANSACTION."""
    updated_at: str | None = None
    """Timestamp when the configuration was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamIAPConfig":
        return cls(
            app_id=d.get("appId"),
            app_ids=d.get("appIds", []),
            created_at=d.get("createdAt"),
            effective_app_ids=d.get("effectiveAppIds", []),
            enable_multiple_app_ids=d.get("enableMultipleAppIds"),
            env=d.get("env"),
            ext=d.get("ext"),
            namespace=d.get("namespace"),
            publisher_authentication_key=d.get("publisherAuthenticationKey"),
            rvn=d.get("rvn"),
            sync_mode=d.get("syncMode"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_ids is not None:
            out["appIds"] = self.app_ids
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.effective_app_ids is not None:
            out["effectiveAppIds"] = self.effective_app_ids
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
        if self.rvn is not None:
            out["rvn"] = self.rvn
        if self.sync_mode is not None:
            out["syncMode"] = self.sync_mode
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
