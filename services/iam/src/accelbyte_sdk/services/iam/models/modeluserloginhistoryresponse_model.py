# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUserLoginHistoryResponse:
    """Single login event record for a user."""

    application_name: str
    """Name of the application used to log in."""
    city: str
    """City derived from the login IP address."""
    country: str
    """Country derived from the login IP address."""
    device_id: str
    """Unique identifier for the device used to log in."""
    state: str
    """State or region derived from the login IP address."""
    timestamp: int
    """Unix timestamp of the login event."""
    device_name: str
    """Name of the device used to log in."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserLoginHistoryResponse":
        return cls(
            application_name=d.get("ApplicationName"),
            city=d.get("City"),
            country=d.get("Country"),
            device_id=d.get("DeviceId"),
            state=d.get("State"),
            timestamp=d.get("Timestamp"),
            device_name=d.get("deviceName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.application_name is not None:
            out["ApplicationName"] = self.application_name
        if self.city is not None:
            out["City"] = self.city
        if self.country is not None:
            out["Country"] = self.country
        if self.device_id is not None:
            out["DeviceId"] = self.device_id
        if self.state is not None:
            out["State"] = self.state
        if self.timestamp is not None:
            out["Timestamp"] = self.timestamp
        if self.device_name is not None:
            out["deviceName"] = self.device_name
        return out
