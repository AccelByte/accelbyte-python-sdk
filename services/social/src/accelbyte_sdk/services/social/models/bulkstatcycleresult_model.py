# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .statcycleinfo_model import StatCycleInfo


@dataclass(kw_only=True)
class BulkStatCycleResult:
    """Response containing the list of stat cycles returned by a bulk retrieval."""

    data: list[StatCycleInfo]
    """List of stat cycle details returned by the bulk operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatCycleResult":
        return cls(
            data=[StatCycleInfo.from_dict(x) for x in d.get("data") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        return out
