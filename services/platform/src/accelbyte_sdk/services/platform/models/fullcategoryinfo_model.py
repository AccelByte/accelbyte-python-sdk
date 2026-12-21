# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FullCategoryInfo:
    """Full details of a store category, including its path, localized names, and hierarchy."""

    category_path: str
    """Full path of this category in the store hierarchy."""
    created_at: str
    """Category created time"""
    localization_display_names: dict[str, str]
    """Category localization display name"""
    namespace: str
    """Category namespace"""
    parent_category_path: str
    """Full path of the parent category in the store hierarchy."""
    root: bool | None = None
    """Whether this is a root-level category with no parent."""
    updated_at: str
    """Category updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullCategoryInfo":
        return cls(
            category_path=d.get("categoryPath"),
            created_at=d.get("createdAt"),
            localization_display_names=d.get("localizationDisplayNames"),
            namespace=d.get("namespace"),
            parent_category_path=d.get("parentCategoryPath"),
            root=d.get("root"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.localization_display_names is not None:
            out["localizationDisplayNames"] = self.localization_display_names
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_category_path is not None:
            out["parentCategoryPath"] = self.parent_category_path
        if self.root is not None:
            out["root"] = self.root
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
