# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Localization:
    """Localized text content for a store item, including title, short description, and long description."""

    description: str | None = None
    """description info"""
    local_ext: dict[str, Any] | None = None
    """Locale-specific extension data for this item."""
    long_description: str | None = None
    """Localized long description of the item."""
    title: str
    """Localized title of the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Localization":
        return cls(
            description=d.get("description"),
            local_ext=d.get("localExt"),
            long_description=d.get("longDescription"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.local_ext is not None:
            out["localExt"] = self.local_ext
        if self.long_description is not None:
            out["longDescription"] = self.long_description
        if self.title is not None:
            out["title"] = self.title
        return out
