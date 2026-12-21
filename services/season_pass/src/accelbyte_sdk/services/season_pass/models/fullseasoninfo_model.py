# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image
from .passinfo_model import PassInfo
from .tier_model import Tier


@dataclass(kw_only=True)
class FullSeasonInfo:
    """A DTO object for season full content."""

    id_: str
    """Unique identifier for the season."""
    images: list[Image] | None = None
    """Season artwork for display across different resolutions."""
    localizations: dict[str, Any]
    """Localization, {language: localization} map"""
    name: str
    """Name, max length is 127"""
    namespace: str
    """Namespace the season belongs to."""
    passes: list[PassInfo]
    """List of passes available in the season."""
    rewards: dict[str, Any]
    """Map of reward definitions available in the season, keyed by reward code."""
    tiers: list[Tier]
    """Ordered list of tier progression levels in the season."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullSeasonInfo":
        return cls(
            id_=d.get("id"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            localizations=d.get("localizations"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            passes=[PassInfo.from_dict(x) for x in d.get("passes") or []],
            rewards=d.get("rewards"),
            tiers=[Tier.from_dict(x) for x in d.get("tiers") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
        if self.localizations is not None:
            out["localizations"] = self.localizations
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.passes is not None:
            out["passes"] = [x.to_dict() for x in self.passes]
        if self.rewards is not None:
            out["rewards"] = self.rewards
        if self.tiers is not None:
            out["tiers"] = [x.to_dict() for x in self.tiers]
        return out
