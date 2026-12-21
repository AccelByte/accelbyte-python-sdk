# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsIcon:
    """Icon metadata used to render achievement imagery."""

    slug: str
    """Identifier for the icon asset."""
    url: str
    """Absolute URL where clients can retrieve the icon asset."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsIcon":
        return cls(
            slug=d.get("slug"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.slug is not None:
            out["slug"] = self.slug
        if self.url is not None:
            out["url"] = self.url
        return out
