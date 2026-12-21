# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonPermissionV1:
    """Permission entry with resource path, action bitmask, and optional schedule constraints."""

    action: int
    """Bitmask value representing the allowed actions."""
    resource: str
    """Resource path this permission applies to."""
    sched_action: int | None = None
    """Action bitmask applied only during the scheduled time range."""
    sched_cron: str | None = None
    """Cron expression defining when the scheduled action is active."""
    sched_range: list[str] | None = None
    """Time range during which the scheduled action is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonPermissionV1":
        return cls(
            action=d.get("Action"),
            resource=d.get("Resource"),
            sched_action=d.get("SchedAction"),
            sched_cron=d.get("SchedCron"),
            sched_range=d.get("SchedRange", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["Action"] = self.action
        if self.resource is not None:
            out["Resource"] = self.resource
        if self.sched_action is not None:
            out["SchedAction"] = self.sched_action
        if self.sched_cron is not None:
            out["SchedCron"] = self.sched_cron
        if self.sched_range is not None:
            out["SchedRange"] = self.sched_range
        return out
