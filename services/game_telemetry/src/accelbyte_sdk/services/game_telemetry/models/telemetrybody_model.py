# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TelemetryBody:
    """A telemetry event submitted by a game client to the streaming pipeline."""

    client_timestamp: str | None = None
    """Timestamp recorded by the client SDK when the event occurred. Format: ISO 8601 (RFC 3339)."""
    device_type: str | None = None
    """The device the player was using when the event occurred."""
    event_id: str | None = None
    """Deprecated. The server generates its own `EventID` and stores it in the data lake, ignoring any value supplied here."""
    event_name: str
    """Name of the event. Allowed characters: Aa-Zz0-9_.-"""
    event_namespace: str
    """Namespace of the relevant game in domain name format. Allowed characters: Aa-Zz0-9_.-"""
    event_timestamp: str | None = None
    """Deprecated. The server generates its own `EventTimestamp` and stores it in the data lake, ignoring any value supplied here. To attach a specific timestamp, use `ClientTimestamp` or add a timestamp subfield to `Payload` instead."""
    payload: dict[str, Any]
    """Arbitrary JSON object containing event-specific data. Size limit: 1 MB."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TelemetryBody":
        return cls(
            client_timestamp=d.get("ClientTimestamp"),
            device_type=d.get("DeviceType"),
            event_id=d.get("EventId"),
            event_name=d.get("EventName"),
            event_namespace=d.get("EventNamespace"),
            event_timestamp=d.get("EventTimestamp"),
            payload=d.get("Payload"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_timestamp is not None:
            out["ClientTimestamp"] = self.client_timestamp
        if self.device_type is not None:
            out["DeviceType"] = self.device_type
        if self.event_id is not None:
            out["EventId"] = self.event_id
        if self.event_name is not None:
            out["EventName"] = self.event_name
        if self.event_namespace is not None:
            out["EventNamespace"] = self.event_namespace
        if self.event_timestamp is not None:
            out["EventTimestamp"] = self.event_timestamp
        if self.payload is not None:
            out["Payload"] = self.payload
        return out
