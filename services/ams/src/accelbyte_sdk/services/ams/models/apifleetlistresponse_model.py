# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apifleetlistitemresponse_model import APIFleetListItemResponse
from .paginationpaginationinfo_model import PaginationPaginationInfo


@dataclass(kw_only=True)
class APIFleetListResponse:
    """Paginated list of fleets."""

    fleets: list[APIFleetListItemResponse]
    """Fleet summaries returned for the current page."""
    paging: PaginationPaginationInfo

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetListResponse":
        return cls(
            fleets=[
                APIFleetListItemResponse.from_dict(x) for x in d.get("fleets") or []
            ],
            paging=PaginationPaginationInfo.from_dict(d["paging"])
            if d.get("paging")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.fleets is not None:
            out["fleets"] = [x.to_dict() for x in self.fleets]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
