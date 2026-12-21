# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Localization:
    """Localization data containing a title and description for a single locale."""

    description: str | None = None
    """description info"""
    title: str | None = None
    """Localized display title for the item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Localization":
        return cls(
            description=d.get("description"),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.description is not None:
            out["description"] = self.description
        if self.title is not None:
            out["title"] = self.title
        return out
