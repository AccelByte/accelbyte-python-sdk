# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .matchmakermatchticketrecord_model import MatchmakerMatchTicketRecord
from .modelspagination_model import ModelsPagination


@dataclass(kw_only=True)
class APIListMatchPoolTicketsResponse:
    """Paginated list of tickets in a match pool queue."""

    data: list[MatchmakerMatchTicketRecord]
    """List of match ticket records currently in the queue."""
    pagination: ModelsPagination | None = None
    total_data: int
    """Total number of tickets currently in the match pool queue."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIListMatchPoolTicketsResponse":
        return cls(
            data=[
                MatchmakerMatchTicketRecord.from_dict(x) for x in d.get("data") or []
            ],
            pagination=ModelsPagination.from_dict(d["pagination"])
            if d.get("pagination")
            else None,
            total_data=d.get("totalData"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.pagination is not None:
            out["pagination"] = self.pagination.to_dict()
        if self.total_data is not None:
            out["totalData"] = self.total_data
        return out
