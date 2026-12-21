# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIImageUpdate:
    """Request body for updating image metadata."""

    added_tags: list[str]
    """Tags to add to the image."""
    is_protected: bool | None = None
    """Whether the system should protect the image from deletion."""
    name: str | None = None
    """Updated name for the image."""
    removed_tags: list[str]
    """Tags to remove from the image."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIImageUpdate":
        return cls(
            added_tags=d.get("addedTags", []),
            is_protected=d.get("isProtected"),
            name=d.get("name"),
            removed_tags=d.get("removedTags", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.added_tags is not None:
            out["addedTags"] = self.added_tags
        if self.is_protected is not None:
            out["isProtected"] = self.is_protected
        if self.name is not None:
            out["name"] = self.name
        if self.removed_tags is not None:
            out["removedTags"] = self.removed_tags
        return out
