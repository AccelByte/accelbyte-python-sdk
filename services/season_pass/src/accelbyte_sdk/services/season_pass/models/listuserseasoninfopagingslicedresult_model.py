# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .listuserseasoninfo_model import ListUserSeasonInfo
from .paging_model import Paging


@dataclass(kw_only=True)
class ListUserSeasonInfoPagingSlicedResult:
    """Paginated result containing a list of user season enrollment records."""

    data: list[ListUserSeasonInfo]
    """List of user season enrollment records returned by the query."""
    paging: Paging | None = None
    total: int | None = None
    """Total number of user season enrollment records matching the query."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ListUserSeasonInfoPagingSlicedResult":
        return cls(
            data=[ListUserSeasonInfo.from_dict(x) for x in d.get("data") or []],
            paging=Paging.from_dict(d["paging"]) if d.get("paging") else None,
            total=d.get("total"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.total is not None:
            out["total"] = self.total
        return out
