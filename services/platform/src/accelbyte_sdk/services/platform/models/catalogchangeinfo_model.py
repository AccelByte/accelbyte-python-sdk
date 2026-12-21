# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CatalogChangeInfo:
    """Catalog change record tracking an item, category, or section modification pending publish."""

    action: str
    """Change action"""
    category_path: str | None = None
    """Category path of the changed item or category."""
    change_id: str
    """Unique identifier for this catalog change."""
    created_at: str
    """Created time"""
    description: str | None = None
    """A description if this change is not directly caused by user action. eg: bundle item"""
    item_id: str | None = None
    """Unique identifier for the changed item."""
    item_type: str | None = None
    """Type of item in this change."""
    namespace: str
    """Game namespace"""
    published_at: str | None = None
    """Publish time"""
    section_id: str | None = None
    """Section id, only exists when change type is section"""
    selected: bool
    """Whether this change has been selected for partial publish."""
    sku: str | None = None
    """Stock-keeping unit code of the changed item."""
    status: str
    """Change status"""
    store_id: str
    """Unique identifier of the store this change belongs to."""
    title: str | None = None
    """Store title or item's name"""
    type_: str | None = None
    """Change type"""
    updated_at: str
    """Updated time"""
    view_id: str | None = None
    """View id, only exists when change type is view"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CatalogChangeInfo":
        return cls(
            action=d.get("action"),
            category_path=d.get("categoryPath"),
            change_id=d.get("changeId"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            item_id=d.get("itemId"),
            item_type=d.get("itemType"),
            namespace=d.get("namespace"),
            published_at=d.get("publishedAt"),
            section_id=d.get("sectionId"),
            selected=d.get("selected"),
            sku=d.get("sku"),
            status=d.get("status"),
            store_id=d.get("storeId"),
            title=d.get("title"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.change_id is not None:
            out["changeId"] = self.change_id
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.published_at is not None:
            out["publishedAt"] = self.published_at
        if self.section_id is not None:
            out["sectionId"] = self.section_id
        if self.selected is not None:
            out["selected"] = self.selected
        if self.sku is not None:
            out["sku"] = self.sku
        if self.status is not None:
            out["status"] = self.status
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.title is not None:
            out["title"] = self.title
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
