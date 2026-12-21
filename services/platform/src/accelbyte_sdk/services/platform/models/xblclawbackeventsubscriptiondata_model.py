# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblClawbackEventSubscriptionData:
    """Subscription data associated with an Xbox clawback event."""

    consumed_duration_in_days: int | None = None
    """Number of subscription days already consumed."""
    date_time: str | None = None
    """Timestamp of the subscription event. Format: ISO 8601."""
    duration_in_days: int | None = None
    """Total duration of the subscription in days."""
    recurrence_id: str | None = None
    """Unique identifier for the subscription recurrence."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblClawbackEventSubscriptionData":
        return cls(
            consumed_duration_in_days=d.get("consumedDurationInDays"),
            date_time=d.get("dateTime"),
            duration_in_days=d.get("durationInDays"),
            recurrence_id=d.get("recurrenceId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.consumed_duration_in_days is not None:
            out["consumedDurationInDays"] = self.consumed_duration_in_days
        if self.date_time is not None:
            out["dateTime"] = self.date_time
        if self.duration_in_days is not None:
            out["durationInDays"] = self.duration_in_days
        if self.recurrence_id is not None:
            out["recurrenceId"] = self.recurrence_id
        return out
