# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .slide_model import Slide


@dataclass(kw_only=True)
class AppInfo:
    """App metadata for a published item, including genre, localization, platform requirements, and media."""

    announcement: str | None = None
    """Announcement text displayed on the app's store page."""
    carousel: list[Slide] | None = None
    """Ordered list of slides shown in the app's store carousel."""
    developer: str | None = None
    """Name of the developer or studio that created the app."""
    forum_url: str | None = None
    """URL of the official community or support forum for the app."""
    genres: list[str] | None = None
    """List of genres that classify the app."""
    item_id: str
    """Unique identifier for the item this app info belongs to."""
    language: str | None = None
    """Language code for this localization."""
    namespace: str
    """Namespace the app belongs to."""
    platform_requirements: dict[str, Any] | None = None
    """Hardware requirements keyed by platform name."""
    platforms: list[str] | None = None
    """Supported platforms"""
    players: list[str] | None = None
    """Supported player modes for the app."""
    primary_genre: str | None = None
    """Primary genre that classifies the app."""
    publisher: str | None = None
    """Name of the publisher who distributes the app."""
    region: str | None = None
    """Region for which this app info applies."""
    release_date: str | None = None
    """Date the app launched. Format: ISO 8601."""
    slogan: str | None = None
    """Short tagline or marketing phrase for the app."""
    website_url: str | None = None
    """URL of the official website for the app."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppInfo":
        return cls(
            announcement=d.get("announcement"),
            carousel=[Slide.from_dict(x) for x in d.get("carousel") or []],
            developer=d.get("developer"),
            forum_url=d.get("forumUrl"),
            genres=d.get("genres", []),
            item_id=d.get("itemId"),
            language=d.get("language"),
            namespace=d.get("namespace"),
            platform_requirements=d.get("platformRequirements"),
            platforms=d.get("platforms", []),
            players=d.get("players", []),
            primary_genre=d.get("primaryGenre"),
            publisher=d.get("publisher"),
            region=d.get("region"),
            release_date=d.get("releaseDate"),
            slogan=d.get("slogan"),
            website_url=d.get("websiteUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.announcement is not None:
            out["announcement"] = self.announcement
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
        if self.language is not None:
            out["language"] = self.language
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
        if self.region is not None:
            out["region"] = self.region
        if self.release_date is not None:
            out["releaseDate"] = self.release_date
        if self.slogan is not None:
            out["slogan"] = self.slogan
        if self.website_url is not None:
            out["websiteUrl"] = self.website_url
        return out
