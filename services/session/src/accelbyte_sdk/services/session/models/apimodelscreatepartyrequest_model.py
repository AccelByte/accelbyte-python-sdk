# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsrequestmember_model import ApimodelsRequestMember


@dataclass(kw_only=True)
class ApimodelsCreatePartyRequest:
    """Request to create a new party session."""

    attributes: dict[str, Any]
    """Custom key-value attributes for the party."""
    configuration_name: str
    """Name of the configuration template to apply to this party."""
    inactive_timeout: int
    """Seconds before the service removes a disconnected member from the party."""
    invite_timeout: int
    """Seconds a player has to respond to an invitation before it expires."""
    joinability: str
    """Controls who can join the party. Valid values: OPEN, INVITE_ONLY, CLOSED."""
    max_players: int
    """Member count cap for the party."""
    members: list[ApimodelsRequestMember]
    """List of initial members to add to the party."""
    min_players: int
    """Member count required for the party."""
    password: str | None = None
    text_chat: bool
    """Whether text chat is active for the party. Defaults to false."""
    type_: str
    """Party type. Valid values: NONE, P2P, DS."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsCreatePartyRequest":
        return cls(
            attributes=d.get("attributes"),
            configuration_name=d.get("configurationName"),
            inactive_timeout=d.get("inactiveTimeout"),
            invite_timeout=d.get("inviteTimeout"),
            joinability=d.get("joinability"),
            max_players=d.get("maxPlayers"),
            members=[
                ApimodelsRequestMember.from_dict(x) for x in d.get("members") or []
            ],
            min_players=d.get("minPlayers"),
            password=d.get("password"),
            text_chat=d.get("textChat"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.configuration_name is not None:
            out["configurationName"] = self.configuration_name
        if self.inactive_timeout is not None:
            out["inactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["inviteTimeout"] = self.invite_timeout
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.max_players is not None:
            out["maxPlayers"] = self.max_players
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.min_players is not None:
            out["minPlayers"] = self.min_players
        if self.password is not None:
            out["password"] = self.password
        if self.text_chat is not None:
            out["textChat"] = self.text_chat
        if self.type_ is not None:
            out["type"] = self.type_
        return out
