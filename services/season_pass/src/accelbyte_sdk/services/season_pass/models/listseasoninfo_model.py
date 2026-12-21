# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ListSeasonInfo:
    """A DTO object for listing season info."""

    created_at: str
    """Season creation timestamp. Format: ISO 8601 (RFC 3339)."""
    default_language: str
    """Default language, BCP 47 language tag"""
    end: str
    """End date time"""
    id_: str
    """Unique identifier for the season."""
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
    def from_dict(cls, d: dict[str, Any]) -> "ListSeasonInfo":
        return cls(
            created_at=d.get("createdAt"),
            default_language=d.get("defaultLanguage"),
            end=d.get("end"),
            id_=d.get("id"),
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
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.default_language is not None:
            out["defaultLanguage"] = self.default_language
        if self.end is not None:
            out["end"] = self.end
        if self.id_ is not None:
            out["id"] = self.id_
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
