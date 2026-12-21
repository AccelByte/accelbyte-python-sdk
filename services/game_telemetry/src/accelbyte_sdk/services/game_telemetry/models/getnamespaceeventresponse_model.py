# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GetNamespaceEventResponse:
    """A single telemetry event recorded under a game namespace."""

    event_id: str
    """Unique identifier for the event."""
    event_name: str
    """Name of the telemetry event, such as player_level_up or match_started."""
    event_namespace: str
    """Namespace of the game that produced the event."""
    event_timestamp: str
    """Timestamp marking when the event occurred. Format: ISO 8601 (RFC 3339)."""
    flight_id: str | None = None
    """Identifier for the flight or session that produced this event."""
    payload: dict[str, Any] | None = None
    """Arbitrary JSON object containing the event-specific data."""
    user_id: str | None = None
    """AccelByte user ID of the player who generated the event."""
    user_namespace: str | None = None
    """Namespace the user belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GetNamespaceEventResponse":
        return cls(
            event_id=d.get("EventId"),
            event_name=d.get("EventName"),
            event_namespace=d.get("EventNamespace"),
            event_timestamp=d.get("EventTimestamp"),
            flight_id=d.get("FlightId"),
            payload=d.get("Payload"),
            user_id=d.get("UserId"),
            user_namespace=d.get("UserNamespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.event_id is not None:
            out["EventId"] = self.event_id
        if self.event_name is not None:
            out["EventName"] = self.event_name
        if self.event_namespace is not None:
            out["EventNamespace"] = self.event_namespace
        if self.event_timestamp is not None:
            out["EventTimestamp"] = self.event_timestamp
        if self.flight_id is not None:
            out["FlightId"] = self.flight_id
        if self.payload is not None:
            out["Payload"] = self.payload
        if self.user_id is not None:
            out["UserId"] = self.user_id
        if self.user_namespace is not None:
            out["UserNamespace"] = self.user_namespace
        return out
