# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDeviceBanRequest:
    """Request to apply a ban to a specific device."""

    comment: str
    """Admin comment explaining the reason for the device ban."""
    device_id: str
    """Unique identifier for the device."""
    device_type: str
    """Device type category."""
    enabled: bool
    """Whether the ban is active."""
    end_date: str
    """Timestamp when the ban expires. Format: ISO 8601 (RFC 3339)."""
    ext: dict[str, Any]
    """Supplemental metadata for the device ban."""
    reason: str
    """Ban reason code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceBanRequest":
        return cls(
            comment=d.get("comment"),
            device_id=d.get("deviceId"),
            device_type=d.get("deviceType"),
            enabled=d.get("enabled"),
            end_date=d.get("endDate"),
            ext=d.get("ext"),
            reason=d.get("reason"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.comment is not None:
            out["comment"] = self.comment
        if self.device_id is not None:
            out["deviceId"] = self.device_id
        if self.device_type is not None:
            out["deviceType"] = self.device_type
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.ext is not None:
            out["ext"] = self.ext
        if self.reason is not None:
            out["reason"] = self.reason
        return out
