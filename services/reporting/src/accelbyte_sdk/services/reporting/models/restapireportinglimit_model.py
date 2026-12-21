# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapicategorylimit_model import RestapiCategoryLimit


@dataclass(kw_only=True)
class RestapiReportingLimit:
    """Rate limiting configuration for reporting, defining time intervals and max reports per user."""

    category_limits: list[RestapiCategoryLimit]
    """Per-category report limits within a ticket."""
    time_interval: int
    """The unit is nanoseconds, must between 1 to 6000000 seconds"""
    user_max_report_per_time_interval: int
    """Must between 1 to 2147483647"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiReportingLimit":
        return cls(
            category_limits=[
                RestapiCategoryLimit.from_dict(x) for x in d.get("categoryLimits") or []
            ],
            time_interval=d.get("timeInterval"),
            user_max_report_per_time_interval=d.get("userMaxReportPerTimeInterval"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.category_limits is not None:
            out["categoryLimits"] = [x.to_dict() for x in self.category_limits]
        if self.time_interval is not None:
            out["timeInterval"] = self.time_interval
        if self.user_max_report_per_time_interval is not None:
            out["userMaxReportPerTimeInterval"] = self.user_max_report_per_time_interval
        return out
