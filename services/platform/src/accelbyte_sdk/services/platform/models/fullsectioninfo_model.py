# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fixedperiodrotationconfig_model import FixedPeriodRotationConfig
from .itemnaming_model import ItemNaming
from .sectionitem_model import SectionItem


@dataclass(kw_only=True)
class FullSectionInfo:
    """Full details of a store section, including rotation configuration, items, and display settings."""

    active: bool
    """Whether the section is currently active."""
    created_at: str
    """View created time"""
    display_order: int | None = None
    """Sort order of the section in the view."""
    end_date: str
    """Date when the section becomes inactive. Format: ISO 8601 (RFC 3339)."""
    ext: dict[str, Any] | None = None
    """Section extension"""
    fixed_period_rotation_config: FixedPeriodRotationConfig | None = None
    """Fixed-period rotation configuration. Required when rotationType is FIXED_PERIOD."""
    item_namings: list[ItemNaming] | None = None
    """Section item namings"""
    items: list[SectionItem] | None = None
    """Section items"""
    localizations: dict[str, Any]
    """Localization, key language, value localization content"""
    name: str
    """Display name of the section."""
    namespace: str
    """Game namespace"""
    rotation_type: str | None = None
    """Rotation type, default is NONE"""
    section_id: str
    """Unique identifier for the section."""
    start_date: str
    """Date when the section becomes active. Format: ISO 8601 (RFC 3339)."""
    updated_at: str
    """View updated time"""
    view_id: str | None = None
    """Unique identifier for the view this section belongs to."""
    view_name: str | None = None
    """Display name of the view this section belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullSectionInfo":
        return cls(
            active=d.get("active"),
            created_at=d.get("createdAt"),
            display_order=d.get("displayOrder"),
            end_date=d.get("endDate"),
            ext=d.get("ext"),
            fixed_period_rotation_config=FixedPeriodRotationConfig.from_dict(
                d["fixedPeriodRotationConfig"]
            )
            if d.get("fixedPeriodRotationConfig")
            else None,
            item_namings=[ItemNaming.from_dict(x) for x in d.get("itemNamings") or []],
            items=[SectionItem.from_dict(x) for x in d.get("items") or []],
            localizations=d.get("localizations"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            rotation_type=d.get("rotationType"),
            section_id=d.get("sectionId"),
            start_date=d.get("startDate"),
            updated_at=d.get("updatedAt"),
            view_id=d.get("viewId"),
            view_name=d.get("viewName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.ext is not None:
            out["ext"] = self.ext
        if self.fixed_period_rotation_config is not None:
            out[
                "fixedPeriodRotationConfig"
            ] = self.fixed_period_rotation_config.to_dict()
        if self.item_namings is not None:
            out["itemNamings"] = [x.to_dict() for x in self.item_namings]
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.rotation_type is not None:
            out["rotationType"] = self.rotation_type
        if self.section_id is not None:
            out["sectionId"] = self.section_id
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        if self.view_name is not None:
            out["viewName"] = self.view_name
        return out
