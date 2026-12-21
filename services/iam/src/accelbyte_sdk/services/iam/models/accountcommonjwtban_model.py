# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonJWTBan:
    """Ban information embedded in a JWT token."""

    ban: str
    """Ban type code."""
    disabled_date: str | None = None
    """Ban disable timestamp, in ISO 8601 (RFC 3339) format."""
    enabled: bool
    """Whether the ban is currently active."""
    end_date: str
    """Timestamp when the ban expires. Format: ISO 8601 (RFC 3339)."""
    targeted_namespace: str
    """Namespace the ban applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonJWTBan":
        return cls(
            ban=d.get("ban"),
            disabled_date=d.get("disabledDate"),
            enabled=d.get("enabled"),
            end_date=d.get("endDate"),
            targeted_namespace=d.get("targetedNamespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban
        if self.disabled_date is not None:
            out["disabledDate"] = self.disabled_date
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.targeted_namespace is not None:
            out["targetedNamespace"] = self.targeted_namespace
        return out
