# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .globalstatiteminfo_model import GlobalStatItemInfo
from .paging_model import Paging


@dataclass(kw_only=True)
class GlobalStatItemPagingSlicedResult:
    """Paginated list of global stat items."""

    data: list[GlobalStatItemInfo]
    """List of global stat items on this page."""
    paging: Paging | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GlobalStatItemPagingSlicedResult":
        return cls(
            data=[GlobalStatItemInfo.from_dict(x) for x in d.get("data") or []],
            paging=Paging.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
