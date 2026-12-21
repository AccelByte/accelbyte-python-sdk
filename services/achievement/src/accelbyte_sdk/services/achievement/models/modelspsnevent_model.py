# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspsneventdata_model import ModelsPSNEventData


@dataclass(kw_only=True)
class ModelsPSNEvent:
    """PlayStation Network event submitted for bulk processing."""

    date_time: str
    """Timestamp when the event occurred."""
    event_data: ModelsPSNEventData
    event_id: str
    """Unique identifier for the event."""
    version: str
    """Version of the event data schema."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPSNEvent":
        return cls(
            date_time=d.get("dateTime"),
            event_data=ModelsPSNEventData.from_dict(d["eventData"])
            if d.get("eventData")
            else None,
            event_id=d.get("eventId"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.date_time is not None:
            out["dateTime"] = self.date_time
        if self.event_data is not None:
            out["eventData"] = self.event_data.to_dict()
        if self.event_id is not None:
            out["eventId"] = self.event_id
        if self.version is not None:
            out["version"] = self.version
        return out
