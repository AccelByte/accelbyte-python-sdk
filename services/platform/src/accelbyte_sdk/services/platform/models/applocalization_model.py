# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppLocalization:
    """Localized marketing text for an app in a specific language."""

    announcement: str | None = None
    """Localized announcement text for this language."""
    slogan: str | None = None
    """Localized tagline or marketing phrase for this language."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppLocalization":
        return cls(
            announcement=d.get("announcement"),
            slogan=d.get("slogan"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.announcement is not None:
            out["announcement"] = self.announcement
        if self.slogan is not None:
            out["slogan"] = self.slogan
        return out
