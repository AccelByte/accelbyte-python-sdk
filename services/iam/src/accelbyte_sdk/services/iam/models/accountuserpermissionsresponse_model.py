# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountUserPermissionsResponse:
    """Permission assigned to a user."""

    action: int
    """Permission action bitmask (1=Create, 2=Read, 4=Update, 8=Delete)."""
    resource: str
    """Resource the permission applies to."""
    sched_action: int | None = None
    """Action bitmask for the scheduled permission period."""
    sched_cron: str | None = None
    """Cron expression defining when the scheduled permission is active."""
    sched_range: list[str] | None = None
    """Date range [start, end] in UTC defining when the scheduled permission is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountUserPermissionsResponse":
        return cls(
            action=d.get("action"),
            resource=d.get("resource"),
            sched_action=d.get("schedAction"),
            sched_cron=d.get("schedCron"),
            sched_range=d.get("schedRange", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.resource is not None:
            out["resource"] = self.resource
        if self.sched_action is not None:
            out["schedAction"] = self.sched_action
        if self.sched_cron is not None:
            out["schedCron"] = self.sched_cron
        if self.sched_range is not None:
            out["schedRange"] = self.sched_range
        return out
