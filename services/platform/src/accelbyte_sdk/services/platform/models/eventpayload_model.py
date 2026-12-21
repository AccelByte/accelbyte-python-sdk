# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EventPayload:
    """Wrapper for the event data object."""

    payload: dict[str, Any] | None = None
    """The event data object."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EventPayload":
        return cls(
            payload=d.get("payload"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.payload is not None:
            out["payload"] = self.payload
        return out
