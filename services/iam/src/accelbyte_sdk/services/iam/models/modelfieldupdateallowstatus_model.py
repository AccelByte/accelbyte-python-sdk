# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelFieldUpdateAllowStatus:
    """Update allowance status for a user profile field."""

    field: str
    """Allow value [dob, username, display_name, country]"""
    next_available_edit_time: int | None = None
    """Unix timestamp in milliseconds when editing next becomes available. Present only when the type is `limited`."""
    remaining_time_in_seconds: int | None = None
    """Seconds remaining until the user can edit this field. Present only when the type is `limited`. A value of 0 means editing is currently allowed."""
    type_: str
    """Allow value [initial_only, limited, unlimited]"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelFieldUpdateAllowStatus":
        return cls(
            field=d.get("field"),
            next_available_edit_time=d.get("nextAvailableEditTime"),
            remaining_time_in_seconds=d.get("remainingTimeInSeconds"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.field is not None:
            out["field"] = self.field
        if self.next_available_edit_time is not None:
            out["nextAvailableEditTime"] = self.next_available_edit_time
        if self.remaining_time_in_seconds is not None:
            out["remainingTimeInSeconds"] = self.remaining_time_in_seconds
        if self.type_ is not None:
            out["type"] = self.type_
        return out
