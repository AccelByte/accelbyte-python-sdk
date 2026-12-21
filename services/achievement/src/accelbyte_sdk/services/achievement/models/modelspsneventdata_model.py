# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPSNEventData:
    """Payload details attached to a PlayStation Network event."""

    event_name: str
    """Name of the event emitted by the platform."""
    properties: dict[str, Any]
    """Event-specific attributes included with the event data."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPSNEventData":
        return cls(
            event_name=d.get("eventName"),
            properties=d.get("properties"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.event_name is not None:
            out["eventName"] = self.event_name
        if self.properties is not None:
            out["properties"] = self.properties
        return out
