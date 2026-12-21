# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDeviceBanResponse:
    """Device ban record, including the ban type, device ID, and timestamps."""

    banned_at: int
    """Unix timestamp of when the ban started."""
    banned_by: str
    """User ID of the administrator who created the ban."""
    comment: str
    """Admin comment explaining the reason for the device ban."""
    device_id: str
    """Unique identifier for the device."""
    device_type: str
    """Device type category."""
    disabled_at: int
    """Unix timestamp of when the ban ended."""
    enabled: bool
    """Whether the ban is currently active."""
    end_date: int
    """Unix timestamp when the ban expires."""
    id_: str
    """Unique identifier for the ban record."""
    namespace: str
    """Namespace the ban applies to."""
    reason: str
    """Ban reason code."""
    target_namespace: str
    """Namespace targeted by the ban."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceBanResponse":
        return cls(
            banned_at=d.get("bannedAt"),
            banned_by=d.get("bannedBy"),
            comment=d.get("comment"),
            device_id=d.get("deviceId"),
            device_type=d.get("deviceType"),
            disabled_at=d.get("disabledAt"),
            enabled=d.get("enabled"),
            end_date=d.get("endDate"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            reason=d.get("reason"),
            target_namespace=d.get("targetNamespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.banned_at is not None:
            out["bannedAt"] = self.banned_at
        if self.banned_by is not None:
            out["bannedBy"] = self.banned_by
        if self.comment is not None:
            out["comment"] = self.comment
        if self.device_id is not None:
            out["deviceId"] = self.device_id
        if self.device_type is not None:
            out["deviceType"] = self.device_type
        if self.disabled_at is not None:
            out["disabledAt"] = self.disabled_at
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.reason is not None:
            out["reason"] = self.reason
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        return out
