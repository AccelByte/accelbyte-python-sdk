# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsUpdateInventoryReq:
    """Request payload for updating inventory capacity settings."""

    inc_max_slots: int
    """Number of additional item slots to add to the inventory capacity."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdateInventoryReq":
        return cls(
            inc_max_slots=d.get("incMaxSlots"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.inc_max_slots is not None:
            out["incMaxSlots"] = self.inc_max_slots
        return out
