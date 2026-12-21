# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelDeviceUserResponse:
    """User session details for a device login."""

    ext: dict[str, Any] | None = None
    """Supplemental session metadata."""
    ip: str
    """IP address used during the login."""
    last_login_time: int
    """Unix timestamp of the last login from this device."""
    namespace: str
    """Namespace the login occurred in."""
    user_id: str
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelDeviceUserResponse":
        return cls(
            ext=d.get("ext"),
            ip=d.get("ip"),
            last_login_time=d.get("lastLoginTime"),
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ext is not None:
            out["ext"] = self.ext
        if self.ip is not None:
            out["ip"] = self.ip
        if self.last_login_time is not None:
            out["lastLoginTime"] = self.last_login_time
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
