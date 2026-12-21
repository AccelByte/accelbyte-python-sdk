# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class V2Entry:
    """A leaderboard ranking entry for a user."""

    additional_data: dict[str, Any] | None = None
    """Extra metadata associated with the ranking entry."""
    hidden: bool | None = None
    """Whether the leaderboard hides the user's ranking from public views."""
    point: float
    """The user's point total on the leaderboard."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "V2Entry":
        return cls(
            additional_data=d.get("additionalData"),
            hidden=d.get("hidden"),
            point=d.get("point"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.hidden is not None:
            out["hidden"] = self.hidden
        if self.point is not None:
            out["point"] = self.point
        return out
