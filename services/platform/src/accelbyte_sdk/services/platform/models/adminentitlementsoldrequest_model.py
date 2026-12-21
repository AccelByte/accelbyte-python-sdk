# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AdminEntitlementSoldRequest:
    """A DTO object for sell entitlement."""

    platform: str | None = None
    """User platform"""
    request_id: str | None = None
    """Optional unique request ID for idempotent sell operations."""
    use_count: int | None = None
    """The use count to sell, 1 for default, durable entitlement only allow 1"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AdminEntitlementSoldRequest":
        return cls(
            platform=d.get("platform"),
            request_id=d.get("requestId"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.platform is not None:
            out["platform"] = self.platform
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
