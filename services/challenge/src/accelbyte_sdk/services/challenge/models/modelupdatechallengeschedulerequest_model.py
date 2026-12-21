# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateChallengeScheduleRequest:
    """Request to update the schedule of a TIED challenge."""

    action: str
    """Scheduled action to apply. Valid values: STOP (retires the challenge), `ACCELERATE` (advances the end time)."""
    end_date: str | None = None
    """New end timestamp for the challenge. Required when the action is `ACCELERATE`. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateChallengeScheduleRequest":
        return cls(
            action=d.get("action"),
            end_date=d.get("endDate"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.end_date is not None:
            out["endDate"] = self.end_date
        return out
