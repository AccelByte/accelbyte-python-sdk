# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .excessstrategy_model import ExcessStrategy
from .image_model import Image


@dataclass(kw_only=True)
class SeasonInfo:
    """A DTO object for season info."""

    auto_claim: bool
    """Whether auto claim rewards"""
    created_at: str
    """Season creation timestamp. Format: ISO 8601 (RFC 3339)."""
    default_language: str
    """Default language, BCP 47 language tag"""
    default_required_exp: int
    """Default required exp for a tier"""
    draft_store_id: str
    """Unique identifier of the draft store associated with this season."""
    end: str
    """End date time"""
    excess_strategy: ExcessStrategy
    """Strategy applied when the user's EXP exceeds the final tier threshold."""
    id_: str
    """Unique identifier for the season."""
    images: list[Image] | None = None
    """Images associated with the season."""
    localizations: dict[str, Any]
    """Localization, {language: localization} map"""
    name: str
    """Name, max length is 127"""
    namespace: str
    """Namespace the season belongs to."""
    pass_codes: list[str] | None = None
    """List of pass codes available in the season."""
    published_at: str | None = None
    """Season publication timestamp. Format: ISO 8601 (RFC 3339)."""
    start: str
    """Start date time"""
    status: str
    """Current status of the season. Valid values: DRAFT, PUBLISHED, RETIRED."""
    tier_item_id: str
    """Identifier of the ecommerce item for tier upgrades."""
    tier_item_name: str
    """Display name of the tier-upgrade ecommerce item."""
    updated_at: str
    """Timestamp when the season was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SeasonInfo":
        return cls(
            auto_claim=d.get("autoClaim"),
            created_at=d.get("createdAt"),
            default_language=d.get("defaultLanguage"),
            default_required_exp=d.get("defaultRequiredExp"),
            draft_store_id=d.get("draftStoreId"),
            end=d.get("end"),
            excess_strategy=ExcessStrategy.from_dict(d["excessStrategy"])
            if d.get("excessStrategy")
            else None,
            id_=d.get("id"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            localizations=d.get("localizations"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            pass_codes=d.get("passCodes", []),
            published_at=d.get("publishedAt"),
            start=d.get("start"),
            status=d.get("status"),
            tier_item_id=d.get("tierItemId"),
            tier_item_name=d.get("tierItemName"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_claim is not None:
            out["autoClaim"] = self.auto_claim
        if self.created_at is not None:
            out["createdAt"] = self.created_at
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
        if self.id_ is not None:
            out["id"] = self.id_
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pass_codes is not None:
            out["passCodes"] = self.pass_codes
        if self.published_at is not None:
            out["publishedAt"] = self.published_at
        if self.start is not None:
            out["start"] = self.start
        if self.status is not None:
            out["status"] = self.status
        if self.tier_item_id is not None:
            out["tierItemId"] = self.tier_item_id
        if self.tier_item_name is not None:
            out["tierItemName"] = self.tier_item_name
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
