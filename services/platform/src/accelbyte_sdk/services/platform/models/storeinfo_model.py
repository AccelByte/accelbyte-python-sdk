# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StoreInfo:
    """Details of a store configuration, including language, region, and publication status."""

    created_at: str
    """Store created time"""
    default_language: str
    """Default language for the store, used when a locale-specific version is unavailable."""
    default_region: str
    """Default region for the store, used when a region-specific price is unavailable."""
    description: str | None = None
    """Store description"""
    namespace: str
    """Game namespace."""
    published: bool
    """Whether the store is published and visible to players."""
    published_time: str | None = None
    """Store published time"""
    store_id: str
    """Unique identifier for the store."""
    supported_languages: list[str]
    """Store supported language"""
    supported_regions: list[str]
    """Store supported regions"""
    title: str
    """Store title"""
    updated_at: str
    """Store updated time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StoreInfo":
        return cls(
            created_at=d.get("createdAt"),
            default_language=d.get("defaultLanguage"),
            default_region=d.get("defaultRegion"),
            description=d.get("description"),
            namespace=d.get("namespace"),
            published=d.get("published"),
            published_time=d.get("publishedTime"),
            store_id=d.get("storeId"),
            supported_languages=d.get("supportedLanguages", []),
            supported_regions=d.get("supportedRegions", []),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.default_language is not None:
            out["defaultLanguage"] = self.default_language
        if self.default_region is not None:
            out["defaultRegion"] = self.default_region
        if self.description is not None:
            out["description"] = self.description
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.published is not None:
            out["published"] = self.published
        if self.published_time is not None:
            out["publishedTime"] = self.published_time
        if self.store_id is not None:
            out["storeId"] = self.store_id
        if self.supported_languages is not None:
            out["supportedLanguages"] = self.supported_languages
        if self.supported_regions is not None:
            out["supportedRegions"] = self.supported_regions
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
