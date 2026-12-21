# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUser:
    id_: str | None = None
    platform_id: str | None = None
    platform_user_id: str | None = None
    status: str | None = None
    status_v2: str | None = None
    updated_at: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUser":
        return cls(
            id_=d.get("ID"),
            platform_id=d.get("PlatformID"),
            platform_user_id=d.get("PlatformUserID"),
            status=d.get("Status"),
            status_v2=d.get("StatusV2"),
            updated_at=d.get("UpdatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["ID"] = self.id_
        if self.platform_id is not None:
            out["PlatformID"] = self.platform_id
        if self.platform_user_id is not None:
            out["PlatformUserID"] = self.platform_user_id
        if self.status is not None:
            out["Status"] = self.status
        if self.status_v2 is not None:
            out["StatusV2"] = self.status_v2
        if self.updated_at is not None:
            out["UpdatedAt"] = self.updated_at
        return out
