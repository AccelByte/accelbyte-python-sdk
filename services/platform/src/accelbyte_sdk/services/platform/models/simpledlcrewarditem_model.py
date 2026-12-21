# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SimpleDLCRewardItem:
    """Simplified DLC reward item with basic identification."""

    item_name: str | None = None
    """Display name of the DLC reward item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SimpleDLCRewardItem":
        return cls(
            item_name=d.get("itemName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_name is not None:
            out["itemName"] = self.item_name
        return out
