# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fixedperiodrotationconfig_model import FixedPeriodRotationConfig
from .sectionitem_model import SectionItem


@dataclass(kw_only=True)
class SectionUpdate:
    """A DTO object for updating section API call."""

    active: bool | None = None
    """Active, default true"""
    display_order: int | None = None
    """Sort order for this section within the view."""
    end_date: str
    """Date when this section ends. Format: ISO 8601 (RFC 3339)."""
    ext: dict[str, Any] | None = None
    """Section extension"""
    fixed_period_rotation_config: FixedPeriodRotationConfig | None = None
    """Fixed-period rotation configuration. Required when rotation type is FIXED_PERIOD."""
    items: list[SectionItem] | None = None
    """Updated list of items for this section."""
    localizations: dict[str, Any]
    """Localization, key language, value localization content"""
    name: str
    """Section name"""
    rotation_type: str | None = None
    """Rotation type, default is NONE"""
    start_date: str
    """Date when this section starts. Format: ISO 8601 (RFC 3339)."""
    view_id: str | None = None
    """Unique identifier of the view this section belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SectionUpdate":
        return cls(
            active=d.get("active"),
            display_order=d.get("displayOrder"),
            end_date=d.get("endDate"),
            ext=d.get("ext"),
            fixed_period_rotation_config=FixedPeriodRotationConfig.from_dict(
                d["fixedPeriodRotationConfig"]
            )
            if d.get("fixedPeriodRotationConfig")
            else None,
            items=[SectionItem.from_dict(x) for x in d.get("items") or []],
            localizations=d.get("localizations"),
            name=d.get("name"),
            rotation_type=d.get("rotationType"),
            start_date=d.get("startDate"),
            view_id=d.get("viewId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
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
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.rotation_type is not None:
            out["rotationType"] = self.rotation_type
        if self.start_date is not None:
            out["startDate"] = self.start_date
        if self.view_id is not None:
            out["viewId"] = self.view_id
        return out
