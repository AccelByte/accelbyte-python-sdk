# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ViewInfo:
    """Details of a store view, including display order and localized content."""

    created_at: str
    """View created time"""
    description: str | None = None
    """description info"""
    display_order: int
    """Sort order of the view in the storefront."""
    local_ext: dict[str, Any] | None = None
    """Locale-specific extension data for the view."""
    long_description: str | None = None
    """Extended description of the view."""
    name: str
    """View name"""
    namespace: str
    """View namespace"""
    title: str
    """Display title of the view."""
    updated_at: str
    """View updated time"""
    view_id: str
    """Unique identifier for the view."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ViewInfo":
        return cls(
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_order=d.get("displayOrder"),
            local_ext=d.get("localExt"),
            long_description=d.get("longDescription"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.local_ext is not None:
            out["localExt"] = self.local_ext
        if self.long_description is not None:
            out["longDescription"] = self.long_description
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
