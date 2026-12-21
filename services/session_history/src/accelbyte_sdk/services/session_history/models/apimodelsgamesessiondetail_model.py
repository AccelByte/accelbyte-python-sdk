# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelshistory_model import ApimodelsHistory
from .modelsgamesession_model import ModelsGameSession


@dataclass(kw_only=True)
class ApimodelsGameSessionDetail:
    active: bool
    created_at: str
    ds_status_v2: str
    ended: bool
    histories: list[ApimodelsHistory]
    joinability: str
    last_data: ModelsGameSession
    match_pool: str
    namespace: str
    persistent: bool
    pod_name: str
    session_id: str
    session_template: str
    updated_at: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsGameSessionDetail":
        return cls(
            active=d.get("active"),
            created_at=d.get("created_at"),
            ds_status_v2=d.get("ds_status_v2"),
            ended=d.get("ended"),
            histories=[ApimodelsHistory.from_dict(x) for x in d.get("histories") or []],
            joinability=d.get("joinability"),
            last_data=ModelsGameSession.from_dict(d["last_data"])
            if d.get("last_data")
            else None,
            match_pool=d.get("match_pool"),
            namespace=d.get("namespace"),
            persistent=d.get("persistent"),
            pod_name=d.get("pod_name"),
            session_id=d.get("sessionID"),
            session_template=d.get("session_template"),
            updated_at=d.get("updated_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.ds_status_v2 is not None:
            out["ds_status_v2"] = self.ds_status_v2
        if self.ended is not None:
            out["ended"] = self.ended
        if self.histories is not None:
            out["histories"] = [x.to_dict() for x in self.histories]
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.last_data is not None:
            out["last_data"] = self.last_data.to_dict()
        if self.match_pool is not None:
            out["match_pool"] = self.match_pool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.persistent is not None:
            out["persistent"] = self.persistent
        if self.pod_name is not None:
            out["pod_name"] = self.pod_name
        if self.session_id is not None:
            out["sessionID"] = self.session_id
        if self.session_template is not None:
            out["session_template"] = self.session_template
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
