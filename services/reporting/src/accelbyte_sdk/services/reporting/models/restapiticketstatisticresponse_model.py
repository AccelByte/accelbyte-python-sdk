# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiTicketStatisticResponse:
    """Ticket count statistics for a namespace."""

    moderated_count: int
    """Number of moderated tickets."""
    open_count: int
    """Number of tickets currently in OPEN status."""
    total_count: int
    """Total number of tickets."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiTicketStatisticResponse":
        return cls(
            moderated_count=d.get("moderatedCount"),
            open_count=d.get("openCount"),
            total_count=d.get("totalCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.moderated_count is not None:
            out["moderatedCount"] = self.moderated_count
        if self.open_count is not None:
            out["openCount"] = self.open_count
        if self.total_count is not None:
            out["totalCount"] = self.total_count
        return out
