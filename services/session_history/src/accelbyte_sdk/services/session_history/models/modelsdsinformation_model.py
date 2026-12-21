# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsgameserver_model import ModelsGameServer


@dataclass(kw_only=True)
class ModelsDSInformation:
    requested_at: str | None = None
    server: ModelsGameServer | None = None
    status: str | None = None
    status_v2: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDSInformation":
        return cls(
            requested_at=d.get("RequestedAt"),
            server=ModelsGameServer.from_dict(d["Server"]) if d.get("Server") else None,
            status=d.get("Status"),
            status_v2=d.get("StatusV2"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.requested_at is not None:
            out["RequestedAt"] = self.requested_at
        if self.server is not None:
            out["Server"] = self.server.to_dict()
        if self.status is not None:
            out["Status"] = self.status
        if self.status_v2 is not None:
            out["StatusV2"] = self.status_v2
        return out
