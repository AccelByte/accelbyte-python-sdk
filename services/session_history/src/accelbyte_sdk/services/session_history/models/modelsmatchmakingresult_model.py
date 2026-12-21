# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsmatchingally_model import ModelsMatchingAlly


@dataclass(kw_only=True)
class ModelsMatchmakingResult:
    channel: str | None = None
    client_version: str | None = None
    deployment: str | None = None
    error_code: int | None = None
    error_message: str | None = None
    game_mode: str | None = None
    joinable: bool | None = None
    match_id: str
    match_session_id: str | None = None
    matching_allies: list[ModelsMatchingAlly]
    namespace: str | None = None
    party_attributes: dict[str, Any] | None = None
    party_id: str | None = None
    queued_at: int
    region: str | None = None
    server_name: str | None = None
    status: str | None = None
    ticket_id: str
    updated_at: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMatchmakingResult":
        return cls(
            channel=d.get("channel"),
            client_version=d.get("client_version"),
            deployment=d.get("deployment"),
            error_code=d.get("error_code"),
            error_message=d.get("error_message"),
            game_mode=d.get("game_mode"),
            joinable=d.get("joinable"),
            match_id=d.get("match_id"),
            match_session_id=d.get("match_session_id"),
            matching_allies=[
                ModelsMatchingAlly.from_dict(x) for x in d.get("matching_allies") or []
            ],
            namespace=d.get("namespace"),
            party_attributes=d.get("party_attributes"),
            party_id=d.get("party_id"),
            queued_at=d.get("queued_at"),
            region=d.get("region"),
            server_name=d.get("server_name"),
            status=d.get("status"),
            ticket_id=d.get("ticket_id"),
            updated_at=d.get("updated_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.channel is not None:
            out["channel"] = self.channel
        if self.client_version is not None:
            out["client_version"] = self.client_version
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.error_code is not None:
            out["error_code"] = self.error_code
        if self.error_message is not None:
            out["error_message"] = self.error_message
        if self.game_mode is not None:
            out["game_mode"] = self.game_mode
        if self.joinable is not None:
            out["joinable"] = self.joinable
        if self.match_id is not None:
            out["match_id"] = self.match_id
        if self.match_session_id is not None:
            out["match_session_id"] = self.match_session_id
        if self.matching_allies is not None:
            out["matching_allies"] = [x.to_dict() for x in self.matching_allies]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.party_attributes is not None:
            out["party_attributes"] = self.party_attributes
        if self.party_id is not None:
            out["party_id"] = self.party_id
        if self.queued_at is not None:
            out["queued_at"] = self.queued_at
        if self.region is not None:
            out["region"] = self.region
        if self.server_name is not None:
            out["server_name"] = self.server_name
        if self.status is not None:
            out["status"] = self.status
        if self.ticket_id is not None:
            out["ticket_id"] = self.ticket_id
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
