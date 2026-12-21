# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformDLCAggResponse:
    """Total DLC entitlement count for a user."""

    total_count: int
    """Total number of DLC entitlements owned by the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformDLCAggResponse":
        return cls(
            total_count=d.get("totalCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.total_count is not None:
            out["totalCount"] = self.total_count
        return out
