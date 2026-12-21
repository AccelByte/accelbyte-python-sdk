# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SectionItem:
    """Item displayed within a store section."""

    id_: str
    """Unique identifier for the item."""
    sku: str | None = None
    """SKU of the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SectionItem":
        return cls(
            id_=d.get("id"),
            sku=d.get("sku"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.sku is not None:
            out["sku"] = self.sku
        return out
