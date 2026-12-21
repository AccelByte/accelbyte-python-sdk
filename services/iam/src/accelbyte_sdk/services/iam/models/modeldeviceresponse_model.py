# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modeldevicebanresponse_model import ModelDeviceBanResponse


@dataclass(kw_only=True)
class ModelDeviceResponse:
    """Device details including type, IP address, and last login."""

    ban: ModelDeviceBanResponse | None = None
    device_id: str
    """Unique identifier for the device."""
    device_type: str
    """Device type category."""
    ext: dict[str, Any] | None = None
    """Supplemental device metadata."""
    ip: str
    """IP address of the device."""
    last_login_time: int
    """Unix timestamp of the last login from this device."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceResponse":
        return cls(
            ban=ModelDeviceBanResponse.from_dict(d["ban"]) if d.get("ban") else None,
            device_id=d.get("deviceId"),
            device_type=d.get("deviceType"),
            ext=d.get("ext"),
            ip=d.get("ip"),
            last_login_time=d.get("lastLoginTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban.to_dict()
        if self.device_id is not None:
            out["deviceId"] = self.device_id
        if self.device_type is not None:
            out["deviceType"] = self.device_type
        if self.ext is not None:
            out["ext"] = self.ext
        if self.ip is not None:
            out["ip"] = self.ip
        if self.last_login_time is not None:
            out["lastLoginTime"] = self.last_login_time
        return out
