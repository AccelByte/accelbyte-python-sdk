# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIPlayerMetricRecord:
    """Metric record containing the count of players currently in the matchmaking queue."""

    player_in_queue: int
    """Number of players currently waiting in the matchmaking queue."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIPlayerMetricRecord":
        return cls(
            player_in_queue=d.get("playerInQueue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.player_in_queue is not None:
            out["playerInQueue"] = self.player_in_queue
        return out
