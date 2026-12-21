# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StoreCreate:
    """A DTO object for creating store API call."""

    default_language: str | None = None
    """Default language, BCP 47 language tag, default is en"""
    default_region: str | None = None
    """Default region, should be ISO3166-1 alpha-2 two letter, default is US"""
    description: str | None = None
    """Description"""
    supported_languages: list[str] | None = None
    """Languages, BCP 47 language tag"""
    supported_regions: list[str] | None = None
    """Store supported regions, should be ISO3166-1 alpha-2 two letter"""
    title: str
    """Title, it should starts and ends with alphabets uppercase/lowercase or numeric, allowed separators ',.- and white-space, max length is 127"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StoreCreate":
        return cls(
            default_language=d.get("defaultLanguage"),
            default_region=d.get("defaultRegion"),
            description=d.get("description"),
            supported_languages=d.get("supportedLanguages", []),
            supported_regions=d.get("supportedRegions", []),
            title=d.get("title"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.default_language is not None:
            out["defaultLanguage"] = self.default_language
        if self.default_region is not None:
            out["defaultRegion"] = self.default_region
        if self.description is not None:
            out["description"] = self.description
        if self.supported_languages is not None:
            out["supportedLanguages"] = self.supported_languages
        if self.supported_regions is not None:
            out["supportedRegions"] = self.supported_regions
        if self.title is not None:
            out["title"] = self.title
        return out
