# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetServerConnectionInfoResponse:
    """Connection details clients need to connect to a fleet server."""

    expires_at: str
    host: str
    """Host name or address for connecting to the fleet server."""
    logstream_port: int
    """Port used to connect to the fleet server log stream."""
    secret: str
    """Secret token required to authenticate the connection."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetServerConnectionInfoResponse":
        return cls(
            expires_at=d.get("expiresAt"),
            host=d.get("host"),
            logstream_port=d.get("logstreamPort"),
            secret=d.get("secret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.expires_at is not None:
            out["expiresAt"] = self.expires_at
        if self.host is not None:
            out["host"] = self.host
        if self.logstream_port is not None:
            out["logstreamPort"] = self.logstream_port
        if self.secret is not None:
            out["secret"] = self.secret
        return out
