# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .excessstrategy_model import ExcessStrategy
from .image_model import Image


@dataclass(kw_only=True)
class SeasonUpdate:
    """A DTO object for updating season API call."""

    auto_claim: bool | None = None
    """Whether auto claim rewards"""
    default_language: str | None = None
    """Default language, BCP 47 language tag"""
    default_required_exp: int | None = None
    """Default exp required for a tier"""
    draft_store_id: str | None = None
    """Unique identifier of the draft store associated with this season."""
    end: str | None = None
    """End date time"""
    excess_strategy: ExcessStrategy | None = None
    """Strategy applied when the user's EXP exceeds the final tier threshold."""
    images: list[Image] | None = None
    """Images associated with the season."""
    localizations: dict[str, Any] | None = None
    """Localization, {language: localization} map"""
    name: str | None = None
    """Name, max length is 127"""
    start: str | None = None
    """Start date time"""
    tier_item_id: str | None = None
    """Identifier of the ecommerce item for tier upgrades."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SeasonUpdate":
        return cls(
            auto_claim=d.get("autoClaim"),
            default_language=d.get("defaultLanguage"),
            default_required_exp=d.get("defaultRequiredExp"),
            draft_store_id=d.get("draftStoreId"),
            end=d.get("end"),
            excess_strategy=ExcessStrategy.from_dict(d["excessStrategy"])
            if d.get("excessStrategy")
            else None,
            images=[Image.from_dict(x) for x in d.get("images") or []],
            localizations=d.get("localizations"),
            name=d.get("name"),
            start=d.get("start"),
            tier_item_id=d.get("tierItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_claim is not None:
            out["autoClaim"] = self.auto_claim
        if self.default_language is not None:
            out["defaultLanguage"] = self.default_language
        if self.default_required_exp is not None:
            out["defaultRequiredExp"] = self.default_required_exp
        if self.draft_store_id is not None:
            out["draftStoreId"] = self.draft_store_id
        if self.end is not None:
            out["end"] = self.end
        if self.excess_strategy is not None:
            out["excessStrategy"] = self.excess_strategy.to_dict()
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.start is not None:
            out["start"] = self.start
        if self.tier_item_id is not None:
            out["tierItemId"] = self.tier_item_id
        return out
