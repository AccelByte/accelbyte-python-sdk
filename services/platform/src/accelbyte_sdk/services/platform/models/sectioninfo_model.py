# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .iteminfo_model import ItemInfo


@dataclass(kw_only=True)
class SectionInfo:
    """Store section with localized content and item rotation configuration."""

    active: bool
    """Whether this section is currently active."""
    created_at: str
    """Created time"""
    current_rotation_expire_at: str | None = None
    """Only exists when rotation type is FIX_PERIOD or CUSTOM"""
    current_rotation_items: list[ItemInfo] | None = None
    """Current rotation item infos"""
    description: str | None = None
    """description info"""
    display_order: int | None = None
    """Sort order for this section within the view."""
    end_date: str
    """Date when this section ends. Format: ISO 8601 (RFC 3339)."""
    ext: dict[str, Any] | None = None
    """Customized section properties"""
    local_ext: dict[str, Any] | None = None
    """Localization-specific extended properties."""
    long_description: str | None = None
    """Long-form description of the section."""
    name: str
    """Display name of the section."""
    namespace: str
    """Game namespace."""
    section_id: str
    """Unique identifier for this section."""
    start_date: str
    """Date when this section starts. Format: ISO 8601 (RFC 3339)."""
    title: str
    """Title of the section."""
    updated_at: str
    """Updated time"""
    view_id: str
    """Unique identifier of the view this section belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SectionInfo":
        return cls(
            active=d.get("active"),
            created_at=d.get("createdAt"),
            current_rotation_expire_at=d.get("currentRotationExpireAt"),
            current_rotation_items=[
                ItemInfo.from_dict(x) for x in d.get("currentRotationItems") or []
            ],
            description=d.get("description"),
            display_order=d.get("displayOrder"),
            end_date=d.get("endDate"),
            ext=d.get("ext"),
            local_ext=d.get("localExt"),
            long_description=d.get("longDescription"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            section_id=d.get("sectionId"),
            start_date=d.get("startDate"),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.current_rotation_expire_at is not None:
            out["currentRotationExpireAt"] = self.current_rotation_expire_at
        if self.current_rotation_items is not None:
            out["currentRotationItems"] = [
                x.to_dict() for x in self.current_rotation_items
            ]
        if self.description is not None:
            out["description"] = self.description
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.ext is not None:
            out["ext"] = self.ext
        if self.local_ext is not None:
            out["localExt"] = self.local_ext
        if self.long_description is not None:
            out["longDescription"] = self.long_description
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.section_id is not None:
            out["sectionId"] = self.section_id
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
