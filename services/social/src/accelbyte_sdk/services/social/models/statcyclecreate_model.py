# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatCycleCreate:
    """Request body for creating a new stat cycle with reset schedule configuration."""

    cycle_type: str
    """Frequency at which the cycle resets. Valid values: `DAILY`, `WEEKLY`, `MONTHLY`, `ANNUALLY`, `SEASONAL`."""
    description: str | None = None
    """Human-readable description of the stat cycle."""
    end: str | None = None
    """End date time"""
    id_: str | None = None
    """Cycle id"""
    name: str
    """Display name of the stat cycle."""
    reset_date: int | None = None
    """Day of the month on which the cycle resets (1–31). Applicable for monthly and annual cycles."""
    reset_day: int | None = None
    """Reset day of week"""
    reset_month: int | None = None
    """Month of the year on which the cycle resets (1–12). Applicable for annual cycles."""
    reset_time: str
    """Time of day at which the cycle resets. Format: ISO 8601 (RFC 3339)."""
    season_period: int | None = None
    """Duration of the season in days. Applicable for seasonal cycles."""
    start: str
    """Start date time"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatCycleCreate":
        return cls(
            cycle_type=d.get("cycleType"),
            description=d.get("description"),
            end=d.get("end"),
            id_=d.get("id"),
            name=d.get("name"),
            reset_date=d.get("resetDate"),
            reset_day=d.get("resetDay"),
            reset_month=d.get("resetMonth"),
            reset_time=d.get("resetTime"),
            season_period=d.get("seasonPeriod"),
            start=d.get("start"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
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
        return out
