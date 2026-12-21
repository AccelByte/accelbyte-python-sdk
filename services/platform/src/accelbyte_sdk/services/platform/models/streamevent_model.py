# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .streameventbody_model import StreamEventBody


@dataclass(kw_only=True)
class StreamEvent:
    """Event from the payment event stream."""

    body: StreamEventBody | None = None
    event_domain: str | None = None
    """Domain that generated the event."""
    event_source: str | None = None
    """Source service that emitted the event."""
    event_type: str | None = None
    """Type of event emitted."""
    event_version: int | None = None
    """Version number of the event schema."""
    id_: str | None = None
    """Unique identifier for the event."""
    timestamp: str | None = None
    """Timestamp when the event occurred. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StreamEvent":
        return cls(
            body=StreamEventBody.from_dict(d["body"]) if d.get("body") else None,
            event_domain=d.get("eventDomain"),
            event_source=d.get("eventSource"),
            event_type=d.get("eventType"),
            event_version=d.get("eventVersion"),
            id_=d.get("id"),
            timestamp=d.get("timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.body is not None:
            out["body"] = self.body.to_dict()
        if self.event_domain is not None:
            out["eventDomain"] = self.event_domain
        if self.event_source is not None:
            out["eventSource"] = self.event_source
        if self.event_type is not None:
            out["eventType"] = self.event_type
        if self.event_version is not None:
            out["eventVersion"] = self.event_version
        if self.id_ is not None:
            out["id"] = self.id_
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        return out
