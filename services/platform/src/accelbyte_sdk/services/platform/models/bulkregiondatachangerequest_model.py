# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .regiondatachange_model import RegionDataChange


@dataclass(kw_only=True)
class BulkRegionDataChangeRequest:
    """Request body for applying bulk region pricing data changes to an item."""

    changes: list[RegionDataChange] | None = None
    """List of region data changes to apply."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkRegionDataChangeRequest":
        return cls(
            changes=[RegionDataChange.from_dict(x) for x in d.get("changes") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.changes is not None:
            out["changes"] = [x.to_dict() for x in self.changes]
        return out
