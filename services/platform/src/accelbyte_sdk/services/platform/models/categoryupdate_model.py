# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CategoryUpdate:
    """A DTO object for updating category API call."""

    localization_display_names: dict[str, str]
    """Display name, key is language, value is display name, value max length is 255"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CategoryUpdate":
        return cls(
            localization_display_names=d.get("localizationDisplayNames"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.localization_display_names is not None:
            out["localizationDisplayNames"] = self.localization_display_names
        return out
