# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOServiceConfigDTO:
    """Service configuration specifying the protocol and URL for GDPR data operations."""

    protocol: str
    """Communication protocol for the service. Valid values: EVENT, GRPC."""
    skip_ack: bool | None = None
    """Skip waiting for ack event from this service, used in 'EVENT' protocol only."""
    url: str | None = None
    """Url of the service with port number, required in 'GRPC' protocol"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOServiceConfigDTO":
        return cls(
            protocol=d.get("protocol"),
            skip_ack=d.get("skipAck"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.protocol is not None:
            out["protocol"] = self.protocol
        if self.skip_ack is not None:
            out["skipAck"] = self.skip_ack
        if self.url is not None:
            out["url"] = self.url
        return out
