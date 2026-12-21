# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateUserPointAdminV1Response:
    """Updated point total for a user on a leaderboard."""

    point: float
    """The user's updated point total."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateUserPointAdminV1Response":
        return cls(
            point=d.get("point"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.point is not None:
            out["point"] = self.point
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
