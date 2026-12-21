# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class FulfillmentScriptCreate:
    """Request to create a fulfillment script definition."""

    grant_days: str | None = None
    """Javascript script for grant days, expression expected to return integer, -1 means unlimited. It only execute while there's no endDate specified while do fulfillment"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentScriptCreate":
        return cls(
            grant_days=d.get("grantDays"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.grant_days is not None:
            out["grantDays"] = self.grant_days
        return out
