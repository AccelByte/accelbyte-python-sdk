# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsInventoryConfig:
    """Inventory configuration details included in purchase validation requests."""

    slot_used: int | None = None
    """Number of inventory slots used by the item in the referenced inventory configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsInventoryConfig":
        return cls(
            slot_used=d.get("slotUsed"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.slot_used is not None:
            out["slotUsed"] = self.slot_used
        return out
