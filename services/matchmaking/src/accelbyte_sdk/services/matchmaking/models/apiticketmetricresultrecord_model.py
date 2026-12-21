# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APITicketMetricResultRecord:
    """Metric record for a match ticket, containing queue time statistics."""

    queue_time: int
    """Total time the ticket spent in the matchmaking queue, in seconds."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APITicketMetricResultRecord":
        return cls(
            queue_time=d.get("queueTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.queue_time is not None:
            out["queueTime"] = self.queue_time
        return out
