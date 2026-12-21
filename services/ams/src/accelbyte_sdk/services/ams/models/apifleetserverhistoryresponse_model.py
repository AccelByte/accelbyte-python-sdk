# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apifleetserverhistoryeventresponse_model import APIFleetServerHistoryEventResponse


@dataclass(kw_only=True)
class APIFleetServerHistoryResponse:
    """History of state changes for a fleet server."""

    events: list[APIFleetServerHistoryEventResponse]
    """Server history events returned for the request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetServerHistoryResponse":
        return cls(
            events=[
                APIFleetServerHistoryEventResponse.from_dict(x)
                for x in d.get("events") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.events is not None:
            out["events"] = [x.to_dict() for x in self.events]
        return out
