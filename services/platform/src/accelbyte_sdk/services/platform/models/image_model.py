# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Image:
    """Image asset with dimensions and URL references for full-size and thumbnail variants."""

    as_: str | None = None
    """Image for"""
    caption: str | None = None
    """Image caption"""
    height: int
    """Height of the image in pixels."""
    image_url: str
    """URL of the full-size image."""
    small_image_url: str
    """URL of the thumbnail (small) variant of this image."""
    width: int
    """Width of the image in pixels."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Image":
        return cls(
            as_=d.get("as"),
            caption=d.get("caption"),
            height=d.get("height"),
            image_url=d.get("imageUrl"),
            small_image_url=d.get("smallImageUrl"),
            width=d.get("width"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.as_ is not None:
            out["as"] = self.as_
        if self.caption is not None:
            out["caption"] = self.caption
        if self.height is not None:
            out["height"] = self.height
        if self.image_url is not None:
            out["imageUrl"] = self.image_url
        if self.small_image_url is not None:
            out["smallImageUrl"] = self.small_image_url
        if self.width is not None:
            out["width"] = self.width
        return out
