# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ResetJobRequest:
    """Request to reset a background job to a specific time."""

    app_id: str | None = None
    """The steam app id whose polling cursor is reset. Optional while the namespace serves a single steam app, required once multiple app ids is enabled: a reset triggers replay and re-fulfillment, so it is never fanned out across every app implicitly"""
    env: str | None = None
    """Steam env"""
    last_time: str | None = None
    """Timestamp to reset the job's last run time to. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ResetJobRequest":
        return cls(
            app_id=d.get("appId"),
            env=d.get("env"),
            last_time=d.get("lastTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.env is not None:
            out["env"] = self.env
        if self.last_time is not None:
            out["lastTime"] = self.last_time
        return out
