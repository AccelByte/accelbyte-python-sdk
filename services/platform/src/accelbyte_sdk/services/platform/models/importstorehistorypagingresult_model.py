# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .importstorehistoryinfo_model import ImportStoreHistoryInfo
from .paging_model import Paging


@dataclass(kw_only=True)
class ImportStoreHistoryPagingResult:
    """Paginated list of store import history records."""

    data: list[ImportStoreHistoryInfo]
    """List of import history records on this page."""
    paging: Paging | None = None
    total: int | None = None
    """Total number of import history records matching the query."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreHistoryPagingResult":
        return cls(
            data=[ImportStoreHistoryInfo.from_dict(x) for x in d.get("data") or []],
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
