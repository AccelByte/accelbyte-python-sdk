# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiActionAPIRequest:
    """Request to register a custom auto-moderation action."""

    action_id: str
    """Auto mod action ID"""
    action_name: str
    """Auto mod action display name"""
    event_name: str
    """Kafka publish event name"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiActionAPIRequest":
        return cls(
            action_id=d.get("actionId"),
            action_name=d.get("actionName"),
            event_name=d.get("eventName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action_id is not None:
            out["actionId"] = self.action_id
        if self.action_name is not None:
            out["actionName"] = self.action_name
        if self.event_name is not None:
            out["eventName"] = self.event_name
        return out
