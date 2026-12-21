# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserPoint:
    """A user's point total and ranking entry on a leaderboard."""

    additional_data: dict[str, Any]
    """Extra metadata associated with the ranking entry."""
    hidden: bool | None = None
    """Whether the leaderboard hides the user's ranking from public views."""
    point: float
    """The user's point total on the leaderboard."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserPoint":
        return cls(
            additional_data=d.get("additionalData"),
            hidden=d.get("hidden"),
            point=d.get("point"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.hidden is not None:
            out["hidden"] = self.hidden
        if self.point is not None:
            out["point"] = self.point
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
