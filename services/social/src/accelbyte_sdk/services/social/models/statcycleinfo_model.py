# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatCycleInfo:
    """Stat cycle definition including schedule configuration and current status."""

    created_at: str
    """Timestamp when the system created the stat cycle. Format: ISO 8601 (RFC 3339)."""
    current_version: int
    """Monotonically increasing version number incremented on each reset."""
    cycle_type: str
    """Frequency at which the cycle resets. Valid values: `DAILY`, `WEEKLY`, `MONTHLY`, `ANNUALLY`, `SEASONAL`."""
    description: str | None = None
    """Human-readable description of the stat cycle."""
    end: str | None = None
    """Timestamp when the cycle ends. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for the stat cycle."""
    name: str
    """Display name of the stat cycle."""
    namespace: str
    """Namespace the stat cycle belongs to."""
    next_reset: str | None = None
    """Timestamp of the next scheduled reset. Format: ISO 8601 (RFC 3339)."""
    reset_date: int | None = None
    """Day of the month on which the cycle resets (1–31). Applicable for monthly and annual cycles."""
    reset_day: int | None = None
    """Day of the week on which the cycle resets (0=Sunday, 6=Saturday). Applicable for weekly cycles."""
    reset_month: int | None = None
    """Month of the year on which the cycle resets (1–12). Applicable for annual cycles."""
    reset_time: str
    """Time of day at which the cycle resets. Format: ISO 8601 (RFC 3339)."""
    season_period: int | None = None
    """Duration of the season in days. Applicable for seasonal cycles."""
    start: str
    """Timestamp when the cycle starts. Format: ISO 8601 (RFC 3339)."""
    status: str
    """Current lifecycle state of the cycle. Valid values: `INIT`, `ACTIVE`, `STOPPED`."""
    updated_at: str
    """Timestamp when the stat cycle was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatCycleInfo":
        return cls(
            created_at=d.get("createdAt"),
            current_version=d.get("currentVersion"),
            cycle_type=d.get("cycleType"),
            description=d.get("description"),
            end=d.get("end"),
            id_=d.get("id"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            next_reset=d.get("nextReset"),
            reset_date=d.get("resetDate"),
            reset_day=d.get("resetDay"),
            reset_month=d.get("resetMonth"),
            reset_time=d.get("resetTime"),
            season_period=d.get("seasonPeriod"),
            start=d.get("start"),
            status=d.get("status"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.current_version is not None:
            out["currentVersion"] = self.current_version
        if self.cycle_type is not None:
            out["cycleType"] = self.cycle_type
        if self.description is not None:
            out["description"] = self.description
        if self.end is not None:
            out["end"] = self.end
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.next_reset is not None:
            out["nextReset"] = self.next_reset
        if self.reset_date is not None:
            out["resetDate"] = self.reset_date
        if self.reset_day is not None:
            out["resetDay"] = self.reset_day
        if self.reset_month is not None:
            out["resetMonth"] = self.reset_month
        if self.reset_time is not None:
            out["resetTime"] = self.reset_time
        if self.season_period is not None:
            out["seasonPeriod"] = self.season_period
        if self.start is not None:
            out["start"] = self.start
        if self.status is not None:
            out["status"] = self.status
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
