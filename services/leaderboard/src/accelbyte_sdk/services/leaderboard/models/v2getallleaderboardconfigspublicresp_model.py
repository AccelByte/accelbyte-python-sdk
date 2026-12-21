# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .v2getleaderboardconfigpublicresp_model import V2GetLeaderboardConfigPublicResp
from .v2pagination_model import V2Pagination


@dataclass(kw_only=True)
class V2GetAllLeaderboardConfigsPublicResp:
    """Paginated list of public leaderboard configurations (v2)."""

    data: list[V2GetLeaderboardConfigPublicResp]
    """List of public leaderboard configuration entries."""
    paging: V2Pagination

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "V2GetAllLeaderboardConfigsPublicResp":
        return cls(
            data=[
                V2GetLeaderboardConfigPublicResp.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=V2Pagination.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
