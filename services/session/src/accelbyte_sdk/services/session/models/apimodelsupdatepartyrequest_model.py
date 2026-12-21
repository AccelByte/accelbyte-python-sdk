# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdatePartyRequest:
    """Request to update an existing party session."""

    attributes: dict[str, Any]
    """Custom key-value attributes for the party."""
    inactive_timeout: int
    """Seconds before the service removes a disconnected member from the party."""
    invite_timeout: int
    """Seconds a player has to respond to an invitation before it expires."""
    joinability: str
    """Controls who can join the party. Valid values: OPEN, INVITE_ONLY, CLOSED."""
    max_players: int
    """Member count cap for the party."""
    min_players: int
    """Member count required for the party."""
    password: str | None = None
    type_: str
    """Party type. Valid values: NONE, P2P, DS."""
    version: int
    """Current version of the party, used for optimistic concurrency control."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdatePartyRequest":
        return cls(
            attributes=d.get("attributes"),
            inactive_timeout=d.get("inactiveTimeout"),
            invite_timeout=d.get("inviteTimeout"),
            joinability=d.get("joinability"),
            max_players=d.get("maxPlayers"),
            min_players=d.get("minPlayers"),
            password=d.get("password"),
            type_=d.get("type"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.inactive_timeout is not None:
            out["inactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["inviteTimeout"] = self.invite_timeout
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.max_players is not None:
            out["maxPlayers"] = self.max_players
        if self.min_players is not None:
            out["minPlayers"] = self.min_players
        if self.password is not None:
            out["password"] = self.password
        if self.type_ is not None:
            out["type"] = self.type_
        if self.version is not None:
            out["version"] = self.version
        return out
