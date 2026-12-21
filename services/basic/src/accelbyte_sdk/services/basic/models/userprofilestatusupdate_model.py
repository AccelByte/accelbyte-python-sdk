# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserProfileStatusUpdate:
    """A DTO object for updating user profile status API call."""

    status: str
    """Status, ACTIVE or INACTIVE"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserProfileStatusUpdate":
        return cls(
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status is not None:
            out["status"] = self.status
        return out
