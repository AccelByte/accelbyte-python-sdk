# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsteam_model import ModelsTeam


@dataclass(kw_only=True)
class ApimodelsUpdateGameSessionRequest:
    """Request to update an existing game session."""

    attributes: dict[str, Any]
    """Custom key-value attributes for the game session."""
    backfill_ticket_id: str
    """Matchmaking backfill ticket ID to associate with the session."""
    client_version: str
    """Required client version to join the session."""
    deployment: str
    """DS deployment name used to provision a dedicated server."""
    fallback_claim_keys: list[str] | None = None
    """List of fallback claim keys used if the preferred DS claim fails."""
    inactive_timeout: int
    """Seconds before the service removes a disconnected player from the session."""
    invite_timeout: int
    """Seconds a player has to respond to an invitation before it expires."""
    joinability: str
    """Controls who can join the session. Valid values: OPEN, INVITE_ONLY, CLOSED."""
    match_pool: str
    """Name of the matchmaking pool associated with this session."""
    max_players: int
    """Player count cap for the session."""
    min_players: int
    """Player count required before requesting a dedicated server."""
    password: str | None = None
    preferred_claim_keys: list[str] | None = None
    """List of preferred claim keys when requesting a dedicated server."""
    requested_regions: list[str]
    """List of preferred regions for dedicated server deployment."""
    teams: list[ModelsTeam]
    """Updated list of team configurations for the session."""
    ticket_i_ds: list[str]
    """List of matchmaking ticket IDs associated with this session."""
    tie_teams_session_lifetime: bool | None = None
    """Whether the session ends when team membership constraints are no longer met. Defaults to false."""
    type_: str
    """Session type. Valid values: NONE, P2P, DS."""
    version: int
    """Current version of the session, used for optimistic concurrency control."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdateGameSessionRequest":
        return cls(
            attributes=d.get("attributes"),
            backfill_ticket_id=d.get("backfillTicketID"),
            client_version=d.get("clientVersion"),
            deployment=d.get("deployment"),
            fallback_claim_keys=d.get("fallbackClaimKeys", []),
            inactive_timeout=d.get("inactiveTimeout"),
            invite_timeout=d.get("inviteTimeout"),
            joinability=d.get("joinability"),
            match_pool=d.get("matchPool"),
            max_players=d.get("maxPlayers"),
            min_players=d.get("minPlayers"),
            password=d.get("password"),
            preferred_claim_keys=d.get("preferredClaimKeys", []),
            requested_regions=d.get("requestedRegions", []),
            teams=[ModelsTeam.from_dict(x) for x in d.get("teams") or []],
            ticket_i_ds=d.get("ticketIDs", []),
            tie_teams_session_lifetime=d.get("tieTeamsSessionLifetime"),
            type_=d.get("type"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.backfill_ticket_id is not None:
            out["backfillTicketID"] = self.backfill_ticket_id
        if self.client_version is not None:
            out["clientVersion"] = self.client_version
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.fallback_claim_keys is not None:
            out["fallbackClaimKeys"] = self.fallback_claim_keys
        if self.inactive_timeout is not None:
            out["inactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["inviteTimeout"] = self.invite_timeout
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.match_pool is not None:
            out["matchPool"] = self.match_pool
        if self.max_players is not None:
            out["maxPlayers"] = self.max_players
        if self.min_players is not None:
            out["minPlayers"] = self.min_players
        if self.password is not None:
            out["password"] = self.password
        if self.preferred_claim_keys is not None:
            out["preferredClaimKeys"] = self.preferred_claim_keys
        if self.requested_regions is not None:
            out["requestedRegions"] = self.requested_regions
        if self.teams is not None:
            out["teams"] = [x.to_dict() for x in self.teams]
        if self.ticket_i_ds is not None:
            out["ticketIDs"] = self.ticket_i_ds
        if self.tie_teams_session_lifetime is not None:
            out["tieTeamsSessionLifetime"] = self.tie_teams_session_lifetime
        if self.type_ is not None:
            out["type"] = self.type_
        if self.version is not None:
            out["version"] = self.version
        return out
