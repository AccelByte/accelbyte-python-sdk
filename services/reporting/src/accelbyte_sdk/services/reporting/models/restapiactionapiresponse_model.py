# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiActionAPIResponse:
    """Custom auto-moderation action registered with the service."""

    action_id: str
    """Unique identifier for the action."""
    action_name: str
    """Display name of the auto-moderation action."""
    event_name: str
    """Event name published when the action triggers."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiActionAPIResponse":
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
