# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apipaginginfo_model import APIPagingInfo
from .apifleetregionalservercounts_model import APIFleetRegionalServerCounts
from .apifleetserverinforesponse_model import APIFleetServerInfoResponse


@dataclass(kw_only=True)
class APIFleetServersResponse:
    """Paginated fleet server listing with regional counts."""

    paging: APIPagingInfo
    regions: list[APIFleetRegionalServerCounts]
    """Regional server counts included with the response."""
    servers: list[APIFleetServerInfoResponse]
    """Fleet servers returned for the current page."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetServersResponse":
        return cls(
            paging=APIPagingInfo.from_dict(d["paging"]) if d.get("paging") else None,
            regions=[
                APIFleetRegionalServerCounts.from_dict(x)
                for x in d.get("regions") or []
            ],
            servers=[
                APIFleetServerInfoResponse.from_dict(x) for x in d.get("servers") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        if self.regions is not None:
            out["regions"] = [x.to_dict() for x in self.regions]
        if self.servers is not None:
            out["servers"] = [x.to_dict() for x in self.servers]
        return out
