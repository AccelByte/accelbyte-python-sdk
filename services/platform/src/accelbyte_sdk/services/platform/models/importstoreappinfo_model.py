# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ImportStoreAppInfo:
    """App item reference within a store import operation."""

    item_id: str | None = None
    """Unique identifier for the app item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreAppInfo":
        return cls(
            item_id=d.get("itemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.item_id is not None:
            out["itemId"] = self.item_id
        return out
