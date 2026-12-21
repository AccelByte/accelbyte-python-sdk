# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsdsinformation_model import ModelsDSInformation
from .modelsuser_model import ModelsUser
from .modelsconfiguration_model import ModelsConfiguration
from .matchmakerteam_model import MatchmakerTeam


@dataclass(kw_only=True)
class ModelsGameSession:
    """A game session created after a successful match, containing team assignments, server details, and session state."""

    ds_information: ModelsDSInformation
    game_mode: str
    """Game mode for this session."""
    is_full: bool
    """Whether the session has reached its player capacity."""
    join_type: str
    """Join type determining how players can enter the session."""
    members: list[ModelsUser]
    """Current members in the game session."""
    attributes: dict[str, Any]
    """Arbitrary key-value attributes for the session, used to store custom game data."""
    backfill_ticket_id: str
    """Unique identifier for the active backfill ticket, if backfill is in progress for this session."""
    configuration: ModelsConfiguration
    created_at: str
    """Timestamp of game session creation. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for the game session."""
    leader_id: str
    """User ID of the session leader."""
    match_pool: str
    """Name of the match pool that created this session."""
    namespace: str
    """Namespace the game session belongs to."""
    teams: list[MatchmakerTeam]
    """Teams formed by the matchmaker for this session."""
    updated_at: str
    """Timestamp when the game session was last updated. Format: ISO 8601 (RFC 3339)."""
    version: int
    """Optimistic-lock version number, incremented on each update."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameSession":
        return cls(
            ds_information=ModelsDSInformation.from_dict(d["DSInformation"])
            if d.get("DSInformation")
            else None,
            game_mode=d.get("GameMode"),
            is_full=d.get("IsFull"),
            join_type=d.get("JoinType"),
            members=[ModelsUser.from_dict(x) for x in d.get("Members") or []],
            attributes=d.get("attributes"),
            backfill_ticket_id=d.get("backfillTicketID"),
            configuration=ModelsConfiguration.from_dict(d["configuration"])
            if d.get("configuration")
            else None,
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            leader_id=d.get("leaderID"),
            match_pool=d.get("matchPool"),
            namespace=d.get("namespace"),
            teams=[MatchmakerTeam.from_dict(x) for x in d.get("teams") or []],
            updated_at=d.get("updatedAt"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ds_information is not None:
            out["DSInformation"] = self.ds_information.to_dict()
        if self.game_mode is not None:
            out["GameMode"] = self.game_mode
        if self.is_full is not None:
            out["IsFull"] = self.is_full
        if self.join_type is not None:
            out["JoinType"] = self.join_type
        if self.members is not None:
            out["Members"] = [x.to_dict() for x in self.members]
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.backfill_ticket_id is not None:
            out["backfillTicketID"] = self.backfill_ticket_id
        if self.configuration is not None:
            out["configuration"] = self.configuration.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.leader_id is not None:
            out["leaderID"] = self.leader_id
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.teams is not None:
            out["teams"] = [x.to_dict() for x in self.teams]
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.version is not None:
            out["version"] = self.version
        return out
