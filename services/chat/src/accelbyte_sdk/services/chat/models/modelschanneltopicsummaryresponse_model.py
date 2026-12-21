# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsChannelTopicSummaryResponse:
    """Summary statistics for channel-type topics."""

    total_channel: int
    """Total number of channel topics."""
    total_shard: int
    """Total number of shards across all channel topics."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsChannelTopicSummaryResponse":
        return cls(
            total_channel=d.get("totalChannel"),
            total_shard=d.get("totalShard"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.total_channel is not None:
            out["totalChannel"] = self.total_channel
        if self.total_shard is not None:
            out["totalShard"] = self.total_shard
        return out
