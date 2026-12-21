# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsLikeState:
    """Like state between the current user and a content item."""

    state: bool
    """Whether the current user has liked the content."""
    user_id: str
    """AccelByte user ID of the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsLikeState":
        return cls(
            state=d.get("state"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.state is not None:
            out["state"] = self.state
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
