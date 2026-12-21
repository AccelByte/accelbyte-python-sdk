# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulliteminfo_model import FullItemInfo
from .paging_model import Paging


@dataclass(kw_only=True)
class FullItemPagingResult:
    """Paged result containing full item information."""

    data: list[FullItemInfo]
    """List of full item records."""
    paging: Paging | None = None
    total: int | None = None
    """Total number of items matching the query."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullItemPagingResult":
        return cls(
            data=[FullItemInfo.from_dict(x) for x in d.get("data") or []],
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
