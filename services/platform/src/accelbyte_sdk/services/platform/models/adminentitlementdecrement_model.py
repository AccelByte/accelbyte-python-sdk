# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AdminEntitlementDecrement:
    """A DTO object for admin entitlement decrement."""

    metadata: dict[str, Any] | None = None
    """Arbitrary metadata forwarded to AGS events; not stored in the database."""
    options: list[str] | None = None
    """Options for OPTIONBOX entitlements specifying which box item to select."""
    platform: str | None = None
    """User platform"""
    request_id: str | None = None
    """Optional unique request ID for idempotent decrement operations."""
    use_count: int | None = None
    """The count to decrease, 1 for default, option box entitlement only allow 1"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AdminEntitlementDecrement":
        return cls(
            metadata=d.get("metadata"),
            options=d.get("options", []),
            platform=d.get("platform"),
            request_id=d.get("requestId"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.options is not None:
            out["options"] = self.options
        if self.platform is not None:
            out["platform"] = self.platform
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
