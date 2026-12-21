# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .slide_model import Slide


@dataclass(kw_only=True)
class AppUpdate:
    """Fields for updating an app item's metadata and store information."""

    carousel: list[Slide] | None = None
    """Updated list of slides for the app's store carousel."""
    developer: str | None = None
    """Developer, it should starts and ends with alphabets uppercase/lowercase or numeric, allowed separators, these symbols ',.-, and white-space, max length is 48"""
    forum_url: str | None = None
    """Forum url, max length 2000"""
    genres: list[str] | None = None
    """Updated list of genres that classify the app."""
    localizations: dict[str, Any] | None = None
    """Localized marketing content keyed by language code."""
    platform_requirements: dict[str, Any] | None = None
    """Updated hardware requirements keyed by platform name."""
    platforms: list[str] | None = None
    """Supported platforms"""
    players: list[str] | None = None
    """Updated supported player modes for the app."""
    primary_genre: str | None = None
    """Updated primary genre that classifies the app."""
    publisher: str | None = None
    """Publisher, it should starts and ends with alphabets uppercase/lowercase or numeric, allowed separators, these symbols ',.-, and white-space, max length is 48"""
    release_date: str | None = None
    """Release date in format yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    website_url: str | None = None
    """Website url, max length is 2000"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppUpdate":
        return cls(
            carousel=[Slide.from_dict(x) for x in d.get("carousel") or []],
            developer=d.get("developer"),
            forum_url=d.get("forumUrl"),
            genres=d.get("genres", []),
            localizations=d.get("localizations"),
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
        if self.localizations is not None:
            out["localizations"] = self.localizations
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
