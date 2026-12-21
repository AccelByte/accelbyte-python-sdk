# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ConnectedNotif:
    connection_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ConnectedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            connection_id=d.get("connectionId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.connection_id is not None:
            out["connectionId"] = self.connection_id
        return out


@dataclass(kw_only=True)
class DisconnectedNotif:
    namespace: str | None = None
    code: int | None = None
    message: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "DisconnectedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            code=d.get("code"),
            message=d.get("message"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.code is not None:
            out["code"] = self.code
        if self.message is not None:
            out["message"] = self.message
        return out


@dataclass(kw_only=True)
class ServerClaimedNotif:
    namespace: str | None = None
    session_id: str | None = None
    game_mode: str | None = None
    matching_allies: list[MatchingAlly] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ServerClaimedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("namespace"),
            session_id=d.get("session_id"),
            game_mode=d.get("game_mode"),
            matching_allies=[
                MatchingAlly.from_dict(x) for x in d["matching_allies"] or []
            ]
            if "matching_allies" in d
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.session_id is not None:
            out["session_id"] = self.session_id
        if self.game_mode is not None:
            out["game_mode"] = self.game_mode
        if self.matching_allies is not None:
            out["matching_allies"] = [x.to_dict() for x in self.matching_allies]
        return out


@dataclass(kw_only=True)
class MatchingAlly:
    matching_parties: list[MatchingParty] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "MatchingAlly":
        d = d if isinstance(d, dict) else {}
        return cls(
            matching_parties=[
                MatchingParty.from_dict(x) for x in d["matching_parties"] or []
            ]
            if "matching_parties" in d
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.matching_parties is not None:
            out["matching_parties"] = [x.to_dict() for x in self.matching_parties]
        return out


@dataclass(kw_only=True)
class MatchingParty:
    party_id: str | None = None
    party_attributes: dict[str, Any] | None = None
    party_members: list[MatchingPartyMember] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "MatchingParty":
        d = d if isinstance(d, dict) else {}
        return cls(
            party_id=d.get("party_id"),
            party_attributes=d.get("party_attributes"),
            party_members=[
                MatchingPartyMember.from_dict(x) for x in d["party_members"] or []
            ]
            if "party_members" in d
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.party_id is not None:
            out["party_id"] = self.party_id
        if self.party_attributes is not None:
            out["party_attributes"] = self.party_attributes
        if self.party_members is not None:
            out["party_members"] = [x.to_dict() for x in self.party_members]
        return out


@dataclass(kw_only=True)
class MatchingPartyMember:
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "MatchingPartyMember":
        d = d if isinstance(d, dict) else {}
        return cls(
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out


@dataclass(kw_only=True)
class BackfillProposalNotif:
    backfill_ticket_id: str | None = None
    proposal_id: str | None = None
    match_pool: str | None = None
    match_session_id: str | None = None
    proposed_teams: list[ProposedTeam] | None = None
    added_tickets: list[BackfillTicket] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BackfillProposalNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            backfill_ticket_id=d.get("BackfillTicketID"),
            proposal_id=d.get("ProposalID"),
            match_pool=d.get("MatchPool"),
            match_session_id=d.get("MatchSessionID"),
            proposed_teams=[ProposedTeam.from_dict(x) for x in d["ProposedTeams"] or []]
            if "ProposedTeams" in d
            else None,
            added_tickets=[BackfillTicket.from_dict(x) for x in d["AddedTickets"] or []]
            if "AddedTickets" in d
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.backfill_ticket_id is not None:
            out["BackfillTicketID"] = self.backfill_ticket_id
        if self.proposal_id is not None:
            out["ProposalID"] = self.proposal_id
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.match_session_id is not None:
            out["MatchSessionID"] = self.match_session_id
        if self.proposed_teams is not None:
            out["ProposedTeams"] = [x.to_dict() for x in self.proposed_teams]
        if self.added_tickets is not None:
            out["AddedTickets"] = [x.to_dict() for x in self.added_tickets]
        return out


@dataclass(kw_only=True)
class ProposedTeam:
    team_id: str | None = None
    user_i_ds: list[str] | None = None
    parties: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "ProposedTeam":
        d = d if isinstance(d, dict) else {}
        return cls(
            team_id=d.get("TeamID"),
            user_i_ds=d.get("UserIDs"),
            parties=d.get("Parties"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.team_id is not None:
            out["TeamID"] = self.team_id
        if self.user_i_ds is not None:
            out["UserIDs"] = self.user_i_ds
        if self.parties is not None:
            out["Parties"] = self.parties
        return out


@dataclass(kw_only=True)
class BackfillTicket:
    ticket_id: str | None = None
    match_pool: str | None = None
    created_at: str | None = None
    latencies: dict[str, int] | None = None
    players: list[BackfillTicketPlayer] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BackfillTicket":
        d = d if isinstance(d, dict) else {}
        return cls(
            ticket_id=d.get("TicketID"),
            match_pool=d.get("MatchPool"),
            created_at=d.get("CreatedAt"),
            latencies=d.get("Latencies"),
            players=[BackfillTicketPlayer.from_dict(x) for x in d["Players"] or []]
            if "Players" in d
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket_id is not None:
            out["TicketID"] = self.ticket_id
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.latencies is not None:
            out["Latencies"] = self.latencies
        if self.players is not None:
            out["Players"] = [x.to_dict() for x in self.players]
        return out


@dataclass(kw_only=True)
class BackfillTicketPlayer:
    player_id: str | None = None
    attributes: dict[str, Any] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BackfillTicketPlayer":
        d = d if isinstance(d, dict) else {}
        return cls(
            player_id=d.get("PlayerID"),
            attributes=d.get("Attributes"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.player_id is not None:
            out["PlayerID"] = self.player_id
        if self.attributes is not None:
            out["Attributes"] = self.attributes
        return out


@dataclass(kw_only=True)
class SessionMemberChangedNotif:
    id_: str | None = None
    namespace: str | None = None
    is_active: bool | None = None
    members: list[SessionMember] | None = None
    teams: list[SessionTeam] | None = None
    ds_information: SessionDSInformation | None = None
    backfill_ticket_id: str | None = None
    match_pool: str | None = None
    configuration: SessionConfiguration | None = None
    created_at: str | None = None
    updated_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionMemberChangedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            id_=d.get("ID"),
            namespace=d.get("Namespace"),
            is_active=d.get("IsActive"),
            members=[SessionMember.from_dict(x) for x in d["Members"] or []]
            if "Members" in d
            else None,
            teams=[SessionTeam.from_dict(x) for x in d["Teams"] or []]
            if "Teams" in d
            else None,
            ds_information=SessionDSInformation.from_dict(d["DSInformation"])
            if d.get("DSInformation") is not None
            else None,
            backfill_ticket_id=d.get("BackfillTicketID"),
            match_pool=d.get("MatchPool"),
            configuration=SessionConfiguration.from_dict(d["Configuration"])
            if d.get("Configuration") is not None
            else None,
            created_at=d.get("CreatedAt"),
            updated_at=d.get("UpdatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.members is not None:
            out["Members"] = [x.to_dict() for x in self.members]
        if self.teams is not None:
            out["Teams"] = [x.to_dict() for x in self.teams]
        if self.ds_information is not None:
            out["DSInformation"] = self.ds_information.to_dict()
        if self.backfill_ticket_id is not None:
            out["BackfillTicketID"] = self.backfill_ticket_id
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.configuration is not None:
            out["Configuration"] = self.configuration.to_dict()
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        return out


@dataclass(kw_only=True)
class SessionMember:
    id_: str | None = None
    status: str | None = None
    status_v2: str | None = None
    previous_status: str | None = None
    platform_id: str | None = None
    updated_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionMember":
        d = d if isinstance(d, dict) else {}
        return cls(
            id_=d.get("ID"),
            status=d.get("Status"),
            status_v2=d.get("StatusV2"),
            previous_status=d.get("PreviousStatus"),
            platform_id=d.get("PlatformID"),
            updated_at=d.get("UpdatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.status is not None:
            out["Status"] = self.status
        if self.status_v2 is not None:
            out["StatusV2"] = self.status_v2
        if self.previous_status is not None:
            out["PreviousStatus"] = self.previous_status
        if self.platform_id is not None:
            out["PlatformID"] = self.platform_id
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        return out


@dataclass(kw_only=True)
class SessionTeam:
    team_id: str | None = None
    user_i_ds: list[str] | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionTeam":
        d = d if isinstance(d, dict) else {}
        return cls(
            team_id=d.get("TeamID"),
            user_i_ds=d.get("UserIDs"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.team_id is not None:
            out["TeamID"] = self.team_id
        if self.user_i_ds is not None:
            out["UserIDs"] = self.user_i_ds
        return out


@dataclass(kw_only=True)
class SessionDSInformation:
    server: SessionServer | None = None
    status_v2: str | None = None
    requested_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionDSInformation":
        d = d if isinstance(d, dict) else {}
        return cls(
            server=SessionServer.from_dict(d["Server"])
            if d.get("Server") is not None
            else None,
            status_v2=d.get("StatusV2"),
            requested_at=d.get("RequestedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.server is not None:
            out["Server"] = self.server.to_dict()
        if self.status_v2 is not None:
            out["StatusV2"] = self.status_v2
        if self.requested_at is not None:
            out["RequestedAt"] = self.requested_at
        return out


@dataclass(kw_only=True)
class SessionServer:
    namespace: str | None = None
    pod_name: str | None = None
    image_version: str | None = None
    ip: str | None = None
    alternate_i_ps: list[str] | None = None
    port: int | None = None
    ports: dict[str, int] | None = None
    protocol: str | None = None
    provider: str | None = None
    region: str | None = None
    status: str | None = None
    session_id: str | None = None
    deployment: str | None = None
    game_version: str | None = None
    is_ok: bool | None = None
    last_update: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionServer":
        d = d if isinstance(d, dict) else {}
        return cls(
            namespace=d.get("Namespace"),
            pod_name=d.get("PodName"),
            image_version=d.get("ImageVersion"),
            ip=d.get("IP"),
            alternate_i_ps=d.get("AlternateIPs"),
            port=d.get("Port"),
            ports=d.get("Ports"),
            protocol=d.get("Protocol"),
            provider=d.get("Provider"),
            region=d.get("Region"),
            status=d.get("Status"),
            session_id=d.get("SessionID"),
            deployment=d.get("Deployment"),
            game_version=d.get("GameVersion"),
            is_ok=d.get("IsOK"),
            last_update=d.get("LastUpdate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.pod_name is not None:
            out["PodName"] = self.pod_name
        if self.image_version is not None:
            out["ImageVersion"] = self.image_version
        if self.ip is not None:
            out["IP"] = self.ip
        if self.alternate_i_ps is not None:
            out["AlternateIPs"] = self.alternate_i_ps
        if self.port is not None:
            out["Port"] = self.port
        if self.ports is not None:
            out["Ports"] = self.ports
        if self.protocol is not None:
            out["Protocol"] = self.protocol
        if self.provider is not None:
            out["Provider"] = self.provider
        if self.region is not None:
            out["Region"] = self.region
        if self.status is not None:
            out["Status"] = self.status
        if self.session_id is not None:
            out["SessionID"] = self.session_id
        if self.deployment is not None:
            out["Deployment"] = self.deployment
        if self.game_version is not None:
            out["GameVersion"] = self.game_version
        if self.is_ok is not None:
            out["IsOK"] = self.is_ok
        if self.last_update is not None:
            out["LastUpdate"] = self.last_update
        return out


@dataclass(kw_only=True)
class SessionConfiguration:
    type_: str | None = None
    min_players: int | None = None
    max_players: int | None = None
    joinability: str | None = None
    requested_regions: list[str] | None = None
    inactive_timeout: int | None = None
    invite_timeout: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionConfiguration":
        d = d if isinstance(d, dict) else {}
        return cls(
            type_=d.get("Type"),
            min_players=d.get("MinPlayers"),
            max_players=d.get("MaxPlayers"),
            joinability=d.get("Joinability"),
            requested_regions=d.get("RequestedRegions"),
            inactive_timeout=d.get("InactiveTimeout"),
            invite_timeout=d.get("InviteTimeout"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.type_ is not None:
            out["Type"] = self.type_
        if self.min_players is not None:
            out["MinPlayers"] = self.min_players
        if self.max_players is not None:
            out["MaxPlayers"] = self.max_players
        if self.joinability is not None:
            out["Joinability"] = self.joinability
        if self.requested_regions is not None:
            out["RequestedRegions"] = self.requested_regions
        if self.inactive_timeout is not None:
            out["InactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["InviteTimeout"] = self.invite_timeout
        return out


@dataclass(kw_only=True)
class SessionEndedNotif:
    session_id: str | None = None
    is_active: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionEndedNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            session_id=d.get("session_id"),
            is_active=d.get("is_active"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.session_id is not None:
            out["session_id"] = self.session_id
        if self.is_active is not None:
            out["is_active"] = self.is_active
        return out


@dataclass(kw_only=True)
class SessionServerSecretNotif:
    secret: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "SessionServerSecretNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            secret=d.get("secret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.secret is not None:
            out["secret"] = self.secret
        return out


@dataclass(kw_only=True)
class BackfillTicketExpireNotif:
    ticket_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> "BackfillTicketExpireNotif":
        d = d if isinstance(d, dict) else {}
        return cls(
            ticket_id=d.get("ticket_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ticket_id is not None:
            out["ticket_id"] = self.ticket_id
        return out


__all__ = [
    "ConnectedNotif",
    "DisconnectedNotif",
    "ServerClaimedNotif",
    "MatchingAlly",
    "MatchingParty",
    "MatchingPartyMember",
    "BackfillProposalNotif",
    "ProposedTeam",
    "BackfillTicket",
    "BackfillTicketPlayer",
    "SessionMemberChangedNotif",
    "SessionMember",
    "SessionTeam",
    "SessionDSInformation",
    "SessionServer",
    "SessionConfiguration",
    "SessionEndedNotif",
    "SessionServerSecretNotif",
    "BackfillTicketExpireNotif",
]
