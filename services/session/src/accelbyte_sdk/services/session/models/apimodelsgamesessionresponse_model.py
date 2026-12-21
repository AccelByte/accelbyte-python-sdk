# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsdsinformationresponse_model import ApimodelsDSInformationResponse
from .apimodelspublicconfiguration_model import ApimodelsPublicConfiguration
from .apimodelsuserresponse_model import ApimodelsUserResponse
from .modelsteam_model import ModelsTeam


@dataclass(kw_only=True)
class ApimodelsGameSessionResponse:
    """Game session details including members, teams, and dedicated server information."""

    ds_information: ApimodelsDSInformationResponse
    attributes: dict[str, Any] | None = None
    """Custom key-value attributes for the game session."""
    backfill_ticket_id: str
    """Matchmaking backfill ticket ID associated with this session."""
    code: str | None = None
    """Join code that players can use to join this session directly."""
    configuration: ApimodelsPublicConfiguration
    created_at: str
    """Timestamp of game session creation. Format: ISO 8601 (RFC 3339)."""
    created_by: str
    """AccelByte user ID of the player who created the session."""
    expired_at: str | None = None
    """Timestamp when the game session expires. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier of the game session."""
    is_active: bool
    """Whether the session currently has at least one active member. Defaults to false."""
    is_full: bool
    """Whether the session has reached its player capacity cap. Defaults to false."""
    leader_id: str
    """AccelByte user ID of the current session leader."""
    match_pool: str
    """Name of the matchmaking pool that created this session."""
    members: list[ApimodelsUserResponse]
    """List of current session members and their statuses."""
    namespace: str
    """Game namespace the session belongs to."""
    storage: dict[str, Any] | None = None
    """Session storage data organized by member user ID."""
    teams: list[ModelsTeam] | None = None
    """List of team configurations in the session."""
    ticket_i_ds: list[str] | None = None
    """List of matchmaking ticket IDs associated with this session."""
    updated_at: str
    """Timestamp when the session was last updated. Format: ISO 8601 (RFC 3339)."""
    version: int
    """Current version of the session, used for optimistic concurrency control."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsGameSessionResponse":
        return cls(
            ds_information=ApimodelsDSInformationResponse.from_dict(d["DSInformation"])
            if d.get("DSInformation")
            else None,
            attributes=d.get("attributes"),
            backfill_ticket_id=d.get("backfillTicketID"),
            code=d.get("code"),
            configuration=ApimodelsPublicConfiguration.from_dict(d["configuration"])
            if d.get("configuration")
            else None,
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            expired_at=d.get("expiredAt"),
            id_=d.get("id"),
            is_active=d.get("isActive"),
            is_full=d.get("isFull"),
            leader_id=d.get("leaderID"),
            match_pool=d.get("matchPool"),
            members=[
                ApimodelsUserResponse.from_dict(x) for x in d.get("members") or []
            ],
            namespace=d.get("namespace"),
            storage=d.get("storage"),
            teams=[ModelsTeam.from_dict(x) for x in d.get("teams") or []],
            ticket_i_ds=d.get("ticketIDs", []),
            updated_at=d.get("updatedAt"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ds_information is not None:
            out["DSInformation"] = self.ds_information.to_dict()
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.backfill_ticket_id is not None:
            out["backfillTicketID"] = self.backfill_ticket_id
        if self.code is not None:
            out["code"] = self.code
        if self.configuration is not None:
            out["configuration"] = self.configuration.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.expired_at is not None:
            out["expiredAt"] = self.expired_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.is_full is not None:
            out["isFull"] = self.is_full
        if self.leader_id is not None:
            out["leaderID"] = self.leader_id
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.members is not None:
            out["members"] = [x.to_dict() for x in self.members]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.storage is not None:
            out["storage"] = self.storage
        if self.teams is not None:
            out["teams"] = [x.to_dict() for x in self.teams]
        if self.ticket_i_ds is not None:
            out["ticketIDs"] = self.ticket_i_ds
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.version is not None:
            out["version"] = self.version
        return out
