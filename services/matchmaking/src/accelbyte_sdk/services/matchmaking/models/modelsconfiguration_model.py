# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsConfiguration:
    """Game session configuration defining player limits, timeouts, joinability, and server deployment settings."""

    client_version: str
    """Lowest client version that can join the session."""
    deployment: str
    """Deployment configuration name used to provision the dedicated server."""
    inactive_timeout: int
    """Duration in seconds before an inactive session is automatically terminated."""
    invite_timeout: int
    """Duration in seconds before an unanswered session invite expires."""
    joinability: str
    """Joinability setting controlling who can join the session."""
    max_players: int
    """Player cap for the session."""
    min_players: int
    """Number of players required to start the session."""
    name: str
    """Name of the session configuration template."""
    requested_regions: list[str]
    """Preferred regions for dedicated server allocation, in priority order."""
    type_: str
    """Session type determining the server provisioning model."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfiguration":
        return cls(
            client_version=d.get("clientVersion"),
            deployment=d.get("deployment"),
            inactive_timeout=d.get("inactiveTimeout"),
            invite_timeout=d.get("inviteTimeout"),
            joinability=d.get("joinability"),
            max_players=d.get("maxPlayers"),
            min_players=d.get("minPlayers"),
            name=d.get("name"),
            requested_regions=d.get("requestedRegions", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_version is not None:
            out["clientVersion"] = self.client_version
        if self.deployment is not None:
            out["deployment"] = self.deployment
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
        if self.name is not None:
            out["name"] = self.name
        if self.requested_regions is not None:
            out["requestedRegions"] = self.requested_regions
        if self.type_ is not None:
            out["type"] = self.type_
        return out
