# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ImportStoreCategoryInfo:
    """Category reference within a store import operation, including its path in the category hierarchy."""

    category_id: str | None = None
    """Unique identifier for this store category."""
    category_path: str | None = None
    """Full path of this category in the store hierarchy (e.g. /weapons/rifles)."""
    namespace: str | None = None
    """Game namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ImportStoreCategoryInfo":
        return cls(
            category_id=d.get("categoryId"),
            category_path=d.get("categoryPath"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_id is not None:
            out["categoryId"] = self.category_id
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
