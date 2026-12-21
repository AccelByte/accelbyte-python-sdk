# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CategoryCreate:
    """A DTO object for creating category API call."""

    category_path: str
    """Category Path, A path separated by '/', start with '/' and end with combination of case of letters, numbers and hyphens, max length is 255, min length is 2"""
    localization_display_names: dict[str, str]
    """Display name, key is language, value is display name, value max length is 255"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CategoryCreate":
        return cls(
            category_path=d.get("categoryPath"),
            localization_display_names=d.get("localizationDisplayNames"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.localization_display_names is not None:
            out["localizationDisplayNames"] = self.localization_display_names
        return out
