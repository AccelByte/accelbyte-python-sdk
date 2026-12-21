# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserpoint_model import ModelsUserPoint
from .modelspaginationv1_model import ModelsPaginationV1


@dataclass(kw_only=True)
class ModelsGetLeaderboardRankingResp:
    """Paginated leaderboard ranking data."""

    data: list[ModelsUserPoint]
    """List of user point entries in ranked order."""
    paging: ModelsPaginationV1

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetLeaderboardRankingResp":
        return cls(
            data=[ModelsUserPoint.from_dict(x) for x in d.get("data") or []],
            paging=ModelsPaginationV1.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
