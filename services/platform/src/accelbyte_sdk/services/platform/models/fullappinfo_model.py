# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .slide_model import Slide


@dataclass(kw_only=True)
class FullAppInfo:
    """Full application metadata for a game, including genre, platform requirements, and store links."""

    carousel: list[Slide] | None = None
    """List of carousel media items displayed on the app's store page."""
    developer: str | None = None
    """Name of the developer who created the application."""
    forum_url: str | None = None
    """URL of the official forum for the application."""
    genres: list[str] | None = None
    """List of genres associated with the application."""
    item_id: str
    """Unique identifier for the catalog item representing the application."""
    localizations: dict[str, Any] | None = None
    """Localized app metadata keyed by language tag."""
    namespace: str
    """Game namespace"""
    platform_requirements: dict[str, Any] | None = None
    """Minimum and recommended system requirements per platform."""
    platforms: list[str] | None = None
    """Supported platforms"""
    players: list[str] | None = None
    """Supported player modes for the application."""
    primary_genre: str | None = None
    """Primary genre of the application. Valid values: Action, Adventure, Casual, FreeToPlay, Indie, MassivelyMultiplayer, RPG, Racing, Simulation, Sports, Strategy."""
    publisher: str | None = None
    """Name of the publisher for the application."""
    release_date: str | None = None
    """Release date of the application. Format: ISO 8601 (RFC 3339)."""
    website_url: str | None = None
    """URL of the official website for the application."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullAppInfo":
        return cls(
            carousel=[Slide.from_dict(x) for x in d.get("carousel") or []],
            developer=d.get("developer"),
            forum_url=d.get("forumUrl"),
            genres=d.get("genres", []),
            item_id=d.get("itemId"),
            localizations=d.get("localizations"),
            namespace=d.get("namespace"),
            platform_requirements=d.get("platformRequirements"),
            platforms=d.get("platforms", []),
            players=d.get("players", []),
            primary_genre=d.get("primaryGenre"),
            publisher=d.get("publisher"),
            release_date=d.get("releaseDate"),
            website_url=d.get("websiteUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.carousel is not None:
            out["carousel"] = [x.to_dict() for x in self.carousel]
        if self.developer is not None:
            out["developer"] = self.developer
        if self.forum_url is not None:
            out["forumUrl"] = self.forum_url
        if self.genres is not None:
            out["genres"] = self.genres
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_requirements is not None:
            out["platformRequirements"] = self.platform_requirements
        if self.platforms is not None:
            out["platforms"] = self.platforms
        if self.players is not None:
            out["players"] = self.players
        if self.primary_genre is not None:
            out["primaryGenre"] = self.primary_genre
        if self.publisher is not None:
            out["publisher"] = self.publisher
        if self.release_date is not None:
            out["releaseDate"] = self.release_date
        if self.website_url is not None:
            out["websiteUrl"] = self.website_url
        return out
