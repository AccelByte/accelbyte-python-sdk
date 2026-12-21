# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class HierarchicalCategoryInfo:
    """Category information with its position in the store hierarchy and nested child categories."""

    category_path: str
    """Full path of this category in the store hierarchy."""
    child_categories: list[HierarchicalCategoryInfo]
    """Child category list"""
    created_at: str
    """Category created time"""
    display_name: str
    """Category display name"""
    namespace: str
    """Category namespace"""
    parent_category_path: str
    """Full path of the parent category in the store hierarchy."""
    root: bool | None = None
    """Whether this is a root-level category with no parent."""
    updated_at: str
    """Category updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "HierarchicalCategoryInfo":
        return cls(
            category_path=d.get("categoryPath"),
            child_categories=[
                HierarchicalCategoryInfo.from_dict(x)
                for x in d.get("childCategories") or []
            ],
            created_at=d.get("createdAt"),
            display_name=d.get("displayName"),
            namespace=d.get("namespace"),
            parent_category_path=d.get("parentCategoryPath"),
            root=d.get("root"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.child_categories is not None:
            out["childCategories"] = [x.to_dict() for x in self.child_categories]
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.parent_category_path is not None:
            out["parentCategoryPath"] = self.parent_category_path
        if self.root is not None:
            out["root"] = self.root
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
