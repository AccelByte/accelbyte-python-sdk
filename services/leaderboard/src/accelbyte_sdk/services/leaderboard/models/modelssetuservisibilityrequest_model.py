# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsSetUserVisibilityRequest:
    """Request body for setting a user's leaderboard visibility."""

    visibility: bool
    """Whether the user should be visible on the leaderboard. Set to false to hide the user's ranking from public views."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsSetUserVisibilityRequest":
        return cls(
            visibility=d.get("visibility"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.visibility is not None:
            out["visibility"] = self.visibility
        return out
