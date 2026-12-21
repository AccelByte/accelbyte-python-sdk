# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateUserPointAdminV1Request:
    """Request body for updating a user's point total on a leaderboard."""

    inc: float
    """Amount to add to the user's current point total. Use a negative value to decrease."""
    latest_value: float
    """Absolute point value to set as the user's latest score."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateUserPointAdminV1Request":
        return cls(
            inc=d.get("inc"),
            latest_value=d.get("latestValue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.inc is not None:
            out["inc"] = self.inc
        if self.latest_value is not None:
            out["latestValue"] = self.latest_value
        return out
