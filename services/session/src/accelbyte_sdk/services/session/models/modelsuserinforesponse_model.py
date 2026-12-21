# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserInfoResponse:
    """Player session activity information including recent play history."""

    last_played_time: str | None = None
    """Timestamp when the player last participated in a session. Format: ISO 8601 (RFC 3339)."""
    match_pool: str | None = None
    """Name of the matchmaking pool last used by the player."""
    namespace: str | None = None
    """Game namespace for the player's activity."""
    platform_name: str | None = None
    """Name of the platform the player is playing on."""
    session_template: str | None = None
    """Name of the session configuration template last used."""
    user_id: str | None = None
    """AccelByte user ID of the player."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserInfoResponse":
        return cls(
            last_played_time=d.get("lastPlayedTime"),
            match_pool=d.get("matchPool"),
            namespace=d.get("namespace"),
            platform_name=d.get("platformName"),
            session_template=d.get("sessionTemplate"),
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.last_played_time is not None:
            out["lastPlayedTime"] = self.last_played_time
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.session_template is not None:
            out["sessionTemplate"] = self.session_template
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
