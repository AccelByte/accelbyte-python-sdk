# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DiscountCategory:
    """Category path and subcategory inclusion settings for a discount restriction."""

    category_path: str
    """The discount category path"""
    include_sub_categories: bool | None = None
    """Whether include sub categories, default is false"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DiscountCategory":
        return cls(
            category_path=d.get("categoryPath"),
            include_sub_categories=d.get("includeSubCategories"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.include_sub_categories is not None:
            out["includeSubCategories"] = self.include_sub_categories
        return out
