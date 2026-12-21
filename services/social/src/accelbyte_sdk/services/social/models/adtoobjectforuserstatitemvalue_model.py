# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ADTOObjectForUserStatItemValue:
    """Stat item value for a user, including the profile ID, stat code, and current value."""

    profile_id: str | None = None
    """Unique identifier for the user profile."""
    stat_code: str | None = None
    """The stat code identifying the stat item."""
    value: float | None = None
    """The current numeric value of the stat item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ADTOObjectForUserStatItemValue":
        return cls(
            profile_id=d.get("profileId"),
            stat_code=d.get("statCode"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.profile_id is not None:
            out["profileId"] = self.profile_id
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.value is not None:
            out["value"] = self.value
        return out
