# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apiqosserver_model import APIQoSServer


@dataclass(kw_only=True)
class APIQoSEndpointResponse:
    """Quality-of-service connection details for a region."""

    servers: list[APIQoSServer]
    """QoS servers returned for the region."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIQoSEndpointResponse":
        return cls(
            servers=[APIQoSServer.from_dict(x) for x in d.get("servers") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.servers is not None:
            out["servers"] = [x.to_dict() for x in self.servers]
        return out
