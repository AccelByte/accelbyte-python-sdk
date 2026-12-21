# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image
from .localizedpassinfo_model import LocalizedPassInfo
from .tier_model import Tier


@dataclass(kw_only=True)
class LocalizedSeasonInfo:
    """A DTO object for public user retrieving season info."""

    auto_claim: bool
    """Whether auto claim rewards"""
    created_at: str
    """Season creation timestamp. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """description info"""
    end: str
    """End date time"""
    id_: str
    """Unique identifier for the season."""
    images: list[Image] | None = None
    """Images associated with the season."""
    language: str
    """Language of the localized content. BCP 47 language tag (e.g. en, zh-Hans)."""
    name: str
    """Name, max length is 127"""
    namespace: str
    """Namespace the season belongs to."""
    pass_codes: list[str] | None = None
    """List of pass codes available in the season."""
    passes: list[LocalizedPassInfo]
    """Localized pass details available in the season."""
    published_at: str | None = None
    """Season publication timestamp. Format: ISO 8601 (RFC 3339)."""
    rewards: dict[str, Any]
    """Rewards available in the season, keyed by reward code."""
    start: str
    """Start date time"""
    status: str
    """Current status of the season. Valid values: DRAFT, PUBLISHED, RETIRED."""
    tier_item_id: str
    """Identifier of the ecommerce item for tier upgrades."""
    tiers: list[Tier]
    """Tiers in the season, in ascending order."""
    title: str | None = None
    """Localized display title for the season."""
    updated_at: str
    """Timestamp when the season was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LocalizedSeasonInfo":
        return cls(
            auto_claim=d.get("autoClaim"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            end=d.get("end"),
            id_=d.get("id"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            language=d.get("language"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            pass_codes=d.get("passCodes", []),
            passes=[LocalizedPassInfo.from_dict(x) for x in d.get("passes") or []],
            published_at=d.get("publishedAt"),
            rewards=d.get("rewards"),
            start=d.get("start"),
            status=d.get("status"),
            tier_item_id=d.get("tierItemId"),
            tiers=[Tier.from_dict(x) for x in d.get("tiers") or []],
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_claim is not None:
            out["autoClaim"] = self.auto_claim
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.end is not None:
            out["end"] = self.end
        if self.id_ is not None:
            out["id"] = self.id_
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.language is not None:
            out["language"] = self.language
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pass_codes is not None:
            out["passCodes"] = self.pass_codes
        if self.passes is not None:
            out["passes"] = [x.to_dict() for x in self.passes]
        if self.published_at is not None:
            out["publishedAt"] = self.published_at
        if self.rewards is not None:
            out["rewards"] = self.rewards
        if self.start is not None:
            out["start"] = self.start
        if self.status is not None:
            out["status"] = self.status
        if self.tier_item_id is not None:
            out["tierItemId"] = self.tier_item_id
        if self.tiers is not None:
            out["tiers"] = [x.to_dict() for x in self.tiers]
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
