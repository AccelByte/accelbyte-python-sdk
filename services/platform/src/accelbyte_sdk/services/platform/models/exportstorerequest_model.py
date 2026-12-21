# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExportStoreRequest:
    """Request to export a store, optionally filtered to specific items."""

    item_ids: list[str] | None = None
    """List of item IDs to include in the export. Exports all items when empty."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExportStoreRequest":
        return cls(
            item_ids=d.get("itemIds", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_ids is not None:
            out["itemIds"] = self.item_ids
        return out
