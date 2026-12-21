# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image


@dataclass(kw_only=True)
class PassInfo:
    """A DTO object for pass info."""

    auto_enroll: bool
    """Whether users are automatically enrolled in this pass."""
    code: str
    """Unique code identifying the pass within the season."""
    created_at: str
    """Pass creation timestamp. Format: ISO 8601 (RFC 3339)."""
    display_order: str
    """Display order of the pass within the season."""
    images: list[Image] | None = None
    """Images associated with the pass."""
    localizations: dict[str, Any]
    """Localization, {language: localization} map"""
    namespace: str
    """Namespace the pass belongs to."""
    pass_item_id: str
    """Identifier of the ecommerce item for this pass."""
    pass_item_name: str
    """Display name of the ecommerce item for this pass."""
    season_id: str
    """Unique identifier of the season this pass belongs to."""
    updated_at: str
    """Timestamp when the pass was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PassInfo":
        return cls(
            auto_enroll=d.get("autoEnroll"),
            code=d.get("code"),
            created_at=d.get("createdAt"),
            display_order=d.get("displayOrder"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            localizations=d.get("localizations"),
            namespace=d.get("namespace"),
            pass_item_id=d.get("passItemId"),
            pass_item_name=d.get("passItemName"),
            season_id=d.get("seasonId"),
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
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pass_item_id is not None:
            out["passItemId"] = self.pass_item_id
        if self.pass_item_name is not None:
            out["passItemName"] = self.pass_item_name
        if self.season_id is not None:
            out["seasonId"] = self.season_id
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
