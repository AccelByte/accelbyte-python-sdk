# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ListViewInfo:
    """Summary of a store view for use in list responses, including display order."""

    created_at: str
    """View created time"""
    display_order: int
    """Sort order for this view within the store. Lower values appear first."""
    name: str
    """View name"""
    namespace: str
    """View namespace"""
    updated_at: str
    """View updated time"""
    view_id: str
    """Unique identifier for this store view."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ListViewInfo":
        return cls(
            created_at=d.get("createdAt"),
            display_order=d.get("displayOrder"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
