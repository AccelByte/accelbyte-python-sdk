# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image


@dataclass(kw_only=True)
class LocalizedPassInfo:
    """A DTO object for public user retrieving pass info."""

    auto_enroll: bool
    """Whether users are automatically enrolled in this pass."""
    code: str
    """Unique code identifying the pass within the season."""
    created_at: str
    """Pass creation timestamp. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """description info"""
    display_order: str
    """Display order of the pass within the season."""
    images: list[Image] | None = None
    """Images associated with the pass."""
    language: str
    """Language of the localized content. BCP 47 language tag (e.g. en, zh-Hans)."""
    namespace: str
    """Namespace the pass belongs to."""
    pass_item_id: str
    """Identifier of the ecommerce item for this pass."""
    season_id: str
    """Unique identifier of the season this pass belongs to."""
    title: str | None = None
    """Localized display title for the pass."""
    updated_at: str
    """Timestamp when the pass was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LocalizedPassInfo":
        return cls(
            auto_enroll=d.get("autoEnroll"),
            code=d.get("code"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_order=d.get("displayOrder"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            language=d.get("language"),
            namespace=d.get("namespace"),
            pass_item_id=d.get("passItemId"),
            season_id=d.get("seasonId"),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_enroll is not None:
            out["autoEnroll"] = self.auto_enroll
        if self.code is not None:
            out["code"] = self.code
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.language is not None:
            out["language"] = self.language
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pass_item_id is not None:
            out["passItemId"] = self.pass_item_id
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
