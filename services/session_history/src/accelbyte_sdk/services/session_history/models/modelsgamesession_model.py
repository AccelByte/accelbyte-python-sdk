# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelssessionconfig_model import ModelsSessionConfig
from .modelsdsinformation_model import ModelsDSInformation
from .modelsuser_model import ModelsUser
from .modelsgamesessionteam_model import ModelsGameSessionTeam


@dataclass(kw_only=True)
class ModelsGameSession:
    attributes: dict[str, Any] | None = None
    backfill_ticket_id: str | None = None
    code: str | None = None
    configuration: ModelsSessionConfig | None = None
    configuration_name: str | None = None
    created_at: str | None = None
    created_by: str | None = None
    ds_information: ModelsDSInformation | None = None
    game_mode: str | None = None
    id_: str | None = None
    is_full: bool | None = None
    leader_id: str | None = None
    match_pool: str | None = None
    members: list[ModelsUser] | None = None
    namespace: str | None = None
    processing_time: int | None = None
    teams: list[ModelsGameSessionTeam] | None = None
    ticket_i_ds: list[str] | None = None
    updated_at: str | None = None
    version: int | None = None
    is_active: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameSession":
        return cls(
            attributes=d.get("Attributes"),
            backfill_ticket_id=d.get("BackfillTicketID"),
            code=d.get("Code"),
            configuration=ModelsSessionConfig.from_dict(d["Configuration"])
            if d.get("Configuration")
            else None,
            configuration_name=d.get("ConfigurationName"),
            created_at=d.get("CreatedAt"),
            created_by=d.get("CreatedBy"),
            ds_information=ModelsDSInformation.from_dict(d["DSInformation"])
            if d.get("DSInformation")
            else None,
            game_mode=d.get("GameMode"),
            id_=d.get("ID"),
            is_full=d.get("IsFull"),
            leader_id=d.get("LeaderID"),
            match_pool=d.get("MatchPool"),
            members=[ModelsUser.from_dict(x) for x in d.get("Members") or []],
            namespace=d.get("Namespace"),
            processing_time=d.get("ProcessingTime"),
            teams=[ModelsGameSessionTeam.from_dict(x) for x in d.get("Teams") or []],
            ticket_i_ds=d.get("TicketIDs", []),
            updated_at=d.get("UpdatedAt"),
            version=d.get("Version"),
            is_active=d.get("isActive"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["Attributes"] = self.attributes
        if self.backfill_ticket_id is not None:
            out["BackfillTicketID"] = self.backfill_ticket_id
        if self.code is not None:
            out["Code"] = self.code
        if self.configuration is not None:
            out["Configuration"] = self.configuration.to_dict()
        if self.configuration_name is not None:
            out["ConfigurationName"] = self.configuration_name
        if self.created_at is not None:
            out["CreatedAt"] = self.created_at
        if self.created_by is not None:
            out["CreatedBy"] = self.created_by
        if self.ds_information is not None:
            out["DSInformation"] = self.ds_information.to_dict()
        if self.game_mode is not None:
            out["GameMode"] = self.game_mode
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.is_full is not None:
            out["IsFull"] = self.is_full
        if self.leader_id is not None:
            out["LeaderID"] = self.leader_id
        if self.match_pool is not None:
            out["MatchPool"] = self.match_pool
        if self.members is not None:
            out["Members"] = [x.to_dict() for x in self.members]
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.processing_time is not None:
            out["ProcessingTime"] = self.processing_time
        if self.teams is not None:
            out["Teams"] = [x.to_dict() for x in self.teams]
        if self.ticket_i_ds is not None:
            out["TicketIDs"] = self.ticket_i_ds
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        if self.version is not None:
            out["Version"] = self.version
        if self.is_active is not None:
            out["isActive"] = self.is_active
        return out
