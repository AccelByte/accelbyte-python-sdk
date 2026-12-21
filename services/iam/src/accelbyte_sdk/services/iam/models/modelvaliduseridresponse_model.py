# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelValidUserIDResponse:
    """Result of a user ID validation check."""

    exists: bool
    """Whether the user exists."""
    user_id: str
    """Unique identifier for the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelValidUserIDResponse":
        return cls(
            exists=d.get("exists"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.exists is not None:
            out["exists"] = self.exists
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
