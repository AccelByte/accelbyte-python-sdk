# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsSessionConfiguration:
    client_version: str | None = None
    deployment: str | None = None
    inactive_timeout: int | None = None
    invite_timeout: int | None = None
    joinability: str | None = None
    max_players: int | None = None
    min_players: int | None = None
    persistent: bool | None = None
    requested_regions: list[str] | None = None
    text_chat: bool | None = None
    type_: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsSessionConfiguration":
        return cls(
            client_version=d.get("ClientVersion"),
            deployment=d.get("Deployment"),
            inactive_timeout=d.get("InactiveTimeout"),
            invite_timeout=d.get("InviteTimeout"),
            joinability=d.get("Joinability"),
            max_players=d.get("MaxPlayers"),
            min_players=d.get("MinPlayers"),
            persistent=d.get("Persistent"),
            requested_regions=d.get("RequestedRegions", []),
            text_chat=d.get("TextChat"),
            type_=d.get("Type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_version is not None:
            out["ClientVersion"] = self.client_version
        if self.deployment is not None:
            out["Deployment"] = self.deployment
        if self.inactive_timeout is not None:
            out["InactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["InviteTimeout"] = self.invite_timeout
        if self.joinability is not None:
            out["Joinability"] = self.joinability
        if self.max_players is not None:
            out["MaxPlayers"] = self.max_players
        if self.min_players is not None:
            out["MinPlayers"] = self.min_players
        if self.persistent is not None:
            out["Persistent"] = self.persistent
        if self.requested_regions is not None:
            out["RequestedRegions"] = self.requested_regions
        if self.text_chat is not None:
            out["TextChat"] = self.text_chat
        if self.type_ is not None:
            out["Type"] = self.type_
        return out
