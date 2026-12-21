# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CategoryInfo:
    """Category information including path, display name, timestamps, and namespace."""

    category_path: str
    """Hierarchical path identifying this category."""
    created_at: str
    """Category created time"""
    display_name: str
    """Category display name"""
    namespace: str
    """Category namespace"""
    parent_category_path: str
    """Hierarchical path of the parent category."""
    root: bool | None = None
    """Whether this is a root category with no parent. Defaults to false."""
    updated_at: str
    """Category updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CategoryInfo":
        return cls(
            category_path=d.get("categoryPath"),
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
