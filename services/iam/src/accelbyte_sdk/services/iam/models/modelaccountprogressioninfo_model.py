# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelprogressioninfo_model import ModelProgressionInfo


@dataclass(kw_only=True)
class ModelAccountProgressionInfo:
    """Account progression details showing identity and platform status."""

    display_name: str | None = None
    """Display name of the account."""
    email: str | None = None
    """Email address of the account."""
    linked_games: list[str]
    """For headlessAccount: list of all namespaces from this headless account. For currentAccount: list of all namespaces that conflict with headlessAccount"""
    platform_id: str | None = None
    """Third-party platform identifier."""
    progressions: list[ModelProgressionInfo] | None = None
    """Progression data of each game account"""
    unique_display_name: str | None = None
    """Unique display name distinct across the namespace."""
    user_name: str | None = None
    """Login username of the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAccountProgressionInfo":
        return cls(
            display_name=d.get("displayName"),
            email=d.get("email"),
            linked_games=d.get("linkedGames", []),
            platform_id=d.get("platformId"),
            progressions=[
                ModelProgressionInfo.from_dict(x) for x in d.get("progressions") or []
            ],
            unique_display_name=d.get("uniqueDisplayName"),
            user_name=d.get("userName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email is not None:
            out["email"] = self.email
        if self.linked_games is not None:
            out["linkedGames"] = self.linked_games
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.progressions is not None:
            out["progressions"] = [x.to_dict() for x in self.progressions]
        if self.unique_display_name is not None:
            out["uniqueDisplayName"] = self.unique_display_name
        if self.user_name is not None:
            out["userName"] = self.user_name
        return out
