# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsblockedplayerdata_model import ModelsBlockedPlayerData


@dataclass(kw_only=True)
class ModelsGetAllPlayerBlockedUsersResponse:
    """List of players blocked by the specified user."""

    data: list[ModelsBlockedPlayerData]
    """Records of players blocked by this user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetAllPlayerBlockedUsersResponse":
        return cls(
            data=[ModelsBlockedPlayerData.from_dict(x) for x in d.get("data") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
