# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .xblclawbackcontract_model import XblClawbackContract


@dataclass(kw_only=True)
class XblClawbackEvent:
    """Xbox clawback event in CloudEvents format."""

    data: XblClawbackContract
    datacontenttype: str | None = None
    """Content type of the event data."""
    id_: str
    """Unique identifier for the event."""
    source: str
    """Source URI of the event."""
    spec_version: str | None = None
    """CloudEvents spec version."""
    subject: str | None = None
    """Subject of the event."""
    time: str | None = None
    """Timestamp of the event. Format: ISO 8601."""
    traceparent: str | None = None
    """Trace parent identifier for distributed tracing."""
    type_: str
    """Type of the clawback event."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblClawbackEvent":
        return cls(
            data=XblClawbackContract.from_dict(d["data"]) if d.get("data") else None,
            datacontenttype=d.get("datacontenttype"),
            id_=d.get("id"),
            source=d.get("source"),
            spec_version=d.get("specVersion"),
            subject=d.get("subject"),
            time=d.get("time"),
            traceparent=d.get("traceparent"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = self.data.to_dict()
        if self.datacontenttype is not None:
            out["datacontenttype"] = self.datacontenttype
        if self.id_ is not None:
            out["id"] = self.id_
        if self.source is not None:
            out["source"] = self.source
        if self.spec_version is not None:
            out["specVersion"] = self.spec_version
        if self.subject is not None:
            out["subject"] = self.subject
        if self.time is not None:
            out["time"] = self.time
        if self.traceparent is not None:
            out["traceparent"] = self.traceparent
        if self.type_ is not None:
            out["type"] = self.type_
        return out
