# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image


@dataclass(kw_only=True)
class PassUpdate:
    """A DTO object for updating pass API call."""

    auto_enroll: bool | None = None
    """Whether users are automatically enrolled in this pass. Applies to free passes only."""
    display_order: int | None = None
    """DisplayOrder for frontend to arrange the pass"""
    images: list[Image] | None = None
    """Images associated with the pass."""
    localizations: dict[str, Any] | None = None
    """Localization, {language: localization} map"""
    pass_item_id: str | None = None
    """Identifier of the ecommerce item for this pass."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PassUpdate":
        return cls(
            auto_enroll=d.get("autoEnroll"),
            display_order=d.get("displayOrder"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            localizations=d.get("localizations"),
            pass_item_id=d.get("passItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_enroll is not None:
            out["autoEnroll"] = self.auto_enroll
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.pass_item_id is not None:
            out["passItemId"] = self.pass_item_id
        return out
