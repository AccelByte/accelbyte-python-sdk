# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FullViewInfo:
    """Full details of a store view, including display order and localized names."""

    created_at: str
    """View created time"""
    display_order: int
    """Sort order of the view in the store."""
    localizations: dict[str, Any]
    """Localization, key language, value localization content"""
    name: str
    """View name"""
    namespace: str
    """View namespace"""
    updated_at: str
    """View updated time"""
    view_id: str
    """Unique identifier for the view."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullViewInfo":
        return cls(
            created_at=d.get("createdAt"),
            display_order=d.get("displayOrder"),
            localizations=d.get("localizations"),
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
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
