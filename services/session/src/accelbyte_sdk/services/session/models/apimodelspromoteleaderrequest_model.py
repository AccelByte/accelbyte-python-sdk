# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsPromoteLeaderRequest:
    """Request to promote a party member to leader."""

    leader_id: str
    """AccelByte user ID of the member to promote as the new leader."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsPromoteLeaderRequest":
        return cls(
            leader_id=d.get("leaderID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.leader_id is not None:
            out["leaderID"] = self.leader_id
        return out
