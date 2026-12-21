# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateContentRequest:
    """Details for updating existing V2 UGC content metadata."""

    custom_attributes: dict[str, Any] | None = None
    """Arbitrary key-value metadata attached to the content."""
    name: str | None = None
    """New display name for the content."""
    sub_type: str | None = None
    """Sub-category of the content type."""
    tags: list[str] | None = None
    """List of tags associated with the content."""
    type_: str | None = None
    """Top-level category of the content."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateContentRequest":
        return cls(
            custom_attributes=d.get("customAttributes"),
            name=d.get("name"),
            sub_type=d.get("subType"),
            tags=d.get("tags", []),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.custom_attributes is not None:
            out["customAttributes"] = self.custom_attributes
        if self.name is not None:
            out["name"] = self.name
        if self.sub_type is not None:
            out["subType"] = self.sub_type
        if self.tags is not None:
            out["tags"] = self.tags
        if self.type_ is not None:
            out["type"] = self.type_
        return out
