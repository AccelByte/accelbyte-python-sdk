# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ViewUpdate:
    """A DTO object for updating view API call."""

    display_order: int | None = None
    """Sort order of the view in the storefront."""
    localizations: dict[str, Any] | None = None
    """Localization, key language, value localization content"""
    name: str
    """View name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ViewUpdate":
        return cls(
            display_order=d.get("displayOrder"),
            localizations=d.get("localizations"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        return out
