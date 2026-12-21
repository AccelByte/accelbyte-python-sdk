# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Slide:
    """Media slide for an item's gallery, such as a screenshot or video."""

    alt: str | None = None
    """Alt text for the slide image."""
    preview_url: str | None = None
    """URL of the preview image for this slide."""
    thumbnail_url: str | None = None
    """URL of the thumbnail for this slide."""
    type_: str | None = None
    """Slide type"""
    url: str | None = None
    """URL of the full-size media asset."""
    video_source: str | None = None
    """Source platform or provider for the video."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Slide":
        return cls(
            alt=d.get("alt"),
            preview_url=d.get("previewUrl"),
            thumbnail_url=d.get("thumbnailUrl"),
            type_=d.get("type"),
            url=d.get("url"),
            video_source=d.get("videoSource"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.alt is not None:
            out["alt"] = self.alt
        if self.preview_url is not None:
            out["previewUrl"] = self.preview_url
        if self.thumbnail_url is not None:
            out["thumbnailUrl"] = self.thumbnail_url
        if self.type_ is not None:
            out["type"] = self.type_
        if self.url is not None:
            out["url"] = self.url
        if self.video_source is not None:
            out["videoSource"] = self.video_source
        return out
