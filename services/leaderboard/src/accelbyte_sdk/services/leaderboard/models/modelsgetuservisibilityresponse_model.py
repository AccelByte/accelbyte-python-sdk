# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsGetUserVisibilityResponse:
    """A user's leaderboard visibility setting."""

    namespace: str
    """Game namespace."""
    user_id: str
    """AccelByte user ID."""
    visibility: bool
    """Whether the user appears on the leaderboard. When false, the leaderboard hides the user's ranking from public views."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetUserVisibilityResponse":
        return cls(
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
            visibility=d.get("visibility"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.visibility is not None:
            out["visibility"] = self.visibility
        return out
