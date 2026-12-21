# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CatalogDefinitionInfo:
    """Definition metadata for a custom catalog field, including type and requirement settings."""

    field: str
    """Actual field name"""
    item_type: str | None = None
    """Item type, not empty if requesting item and the field is for a specified item type only"""
    name: str
    """Name of the custom catalog field."""
    required: bool
    """Whether this is a mandatory field"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CatalogDefinitionInfo":
        return cls(
            field=d.get("field"),
            item_type=d.get("itemType"),
            name=d.get("name"),
            required=d.get("required"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.field is not None:
            out["field"] = self.field
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.name is not None:
            out["name"] = self.name
        if self.required is not None:
            out["required"] = self.required
        return out
