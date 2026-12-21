# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsConfigAlertResponse:
    """Configuration alert settings for a namespace."""

    created_at: str
    """Timestamp of alert creation. Format: ISO 8601 (RFC 3339)."""
    duration_days: int
    """Number of days the alert remains active."""
    namespace: str
    """Game namespace the alert applies to."""
    updated_at: str
    """Timestamp when the alert was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsConfigAlertResponse":
        return cls(
            created_at=d.get("createdAt"),
            duration_days=d.get("durationDays"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.duration_days is not None:
            out["durationDays"] = self.duration_days
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
