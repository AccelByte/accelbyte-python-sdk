# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetLobbyCcuResponse:
    """Current number of players connected to the lobby."""

    count_current_users: int
    """Number of players currently connected to the lobby."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetLobbyCcuResponse":
        return cls(
            count_current_users=d.get("countCurrentUsers"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.count_current_users is not None:
            out["countCurrentUsers"] = self.count_current_users
        return out
