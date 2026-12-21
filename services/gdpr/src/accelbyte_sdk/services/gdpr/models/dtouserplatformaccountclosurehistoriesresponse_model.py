# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .dtouserplatformaccountclosurehistory_model import (
    DTOUserPlatformAccountClosureHistory,
)
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class DTOUserPlatformAccountClosureHistoriesResponse:
    """Paginated list of platform account closure histories for a user."""

    data: list[DTOUserPlatformAccountClosureHistory]
    """Array of platform account closure history records."""
    pagination: ModelsPagination

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "DTOUserPlatformAccountClosureHistoriesResponse":
        return cls(
            data=[
                DTOUserPlatformAccountClosureHistory.from_dict(x)
                for x in d.get("data") or []
            ],
            pagination=ModelsPagination.from_dict(d["pagination"])
            if d.get("pagination")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.pagination is not None:
            out["pagination"] = self.pagination.to_dict()
        return out
