# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsuserleaderboardranking_model import ModelsUserLeaderboardRanking
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class ModelsGetAllUserLeaderboardsResp:
    """Paginated list of a user's rankings across all leaderboards (v3)."""

    data: list[ModelsUserLeaderboardRanking]
    """List of the user's ranking entries across leaderboards."""
    paging: ModelsPagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetAllUserLeaderboardsResp":
        return cls(
            data=[
                ModelsUserLeaderboardRanking.from_dict(x) for x in d.get("data") or []
            ],
            paging=ModelsPagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
