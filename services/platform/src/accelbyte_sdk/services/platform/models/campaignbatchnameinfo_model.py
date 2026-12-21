# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CampaignBatchNameInfo:
    """Name and batch numbers for a code batch within a campaign."""

    batch_name: str
    """Human-readable name for this code batch."""
    batch_nos: list[int]
    """List of batch numbers"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CampaignBatchNameInfo":
        return cls(
            batch_name=d.get("batchName"),
            batch_nos=d.get("batchNos", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.batch_name is not None:
            out["batchName"] = self.batch_name
        if self.batch_nos is not None:
            out["batchNos"] = self.batch_nos
        return out
