# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsConfigAlertRequestCreate:
    """Request to create a configuration alert for a namespace."""

    duration_days: int
    """Number of days the alert remains active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsConfigAlertRequestCreate":
        return cls(
            duration_days=d.get("durationDays"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.duration_days is not None:
            out["durationDays"] = self.duration_days
        return out
