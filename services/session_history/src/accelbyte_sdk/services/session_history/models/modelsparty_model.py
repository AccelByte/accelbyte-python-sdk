# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelssessionconfiguration_model import ModelsSessionConfiguration
from .modelsuser_model import ModelsUser


@dataclass(kw_only=True)
class ModelsParty:
    attributes: dict[str, Any] | None = None
    code: str | None = None
    configuration: ModelsSessionConfiguration | None = None
    configuration_name: str | None = None
    created_at: str | None = None
    created_by: str | None = None
    expired_at: str | None = None
    id_: str | None = None
    is_active: bool | None = None
    is_full: bool | None = None
    leader_id: str | None = None
    members: list[ModelsUser] | None = None
    namespace: str | None = None
    updated_at: str | None = None
    version: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsParty":
        return cls(
            attributes=d.get("Attributes"),
            code=d.get("Code"),
            configuration=ModelsSessionConfiguration.from_dict(d["Configuration"])
            if d.get("Configuration")
            else None,
            configuration_name=d.get("ConfigurationName"),
            created_at=d.get("CreatedAt"),
            created_by=d.get("CreatedBy"),
            expired_at=d.get("ExpiredAt"),
            id_=d.get("ID"),
            is_active=d.get("IsActive"),
            is_full=d.get("IsFull"),
            leader_id=d.get("LeaderID"),
            members=[ModelsUser.from_dict(x) for x in d.get("Members") or []],
            namespace=d.get("Namespace"),
            updated_at=d.get("UpdatedAt"),
            version=d.get("Version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attributes is not None:
            out["Attributes"] = self.attributes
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
        if self.expired_at is not None:
            out["ExpiredAt"] = self.expired_at
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.is_full is not None:
            out["IsFull"] = self.is_full
        if self.leader_id is not None:
            out["LeaderID"] = self.leader_id
        if self.members is not None:
            out["Members"] = [x.to_dict() for x in self.members]
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        if self.version is not None:
            out["Version"] = self.version
        return out
