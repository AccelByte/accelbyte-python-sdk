# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TwitchSyncRequest:
    """Request to sync Twitch IAP entitlements for a user."""

    game_id: str | None = None
    """Unique identifier for the Twitch game."""
    language: str | None = None
    """Language value from language tag. Allowed format: en, en-US. Supported language tags follow RFC5646 and IETF standards."""
    region: str | None = None
    """Country value from ISO countries"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TwitchSyncRequest":
        return cls(
            game_id=d.get("gameId"),
            language=d.get("language"),
            region=d.get("region"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.game_id is not None:
            out["gameId"] = self.game_id
        if self.language is not None:
            out["language"] = self.language
        if self.region is not None:
            out["region"] = self.region
        return out
