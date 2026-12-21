# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamDLCSyncRequest:
    """Request to sync Steam DLC entitlements for a user."""

    app_id: str | None = None
    """Steam app ID. Deprecated."""
    steam_id: str
    """Steam ID of the user"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamDLCSyncRequest":
        return cls(
            app_id=d.get("appId"),
            steam_id=d.get("steamId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.steam_id is not None:
            out["steamId"] = self.steam_id
        return out
