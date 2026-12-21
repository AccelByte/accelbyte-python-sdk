# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class SteamReportJobInfo:
    """Steam report job status and scheduling details."""

    app_id: str | None = None
    """The steam app id this cursor belongs to. One row is returned per env per configured app id."""
    env: str | None = None
    """The environment in which the report is running."""
    id_: str | None = None
    """The unique identifier (UUID) for the report."""
    last_time: str | None = None
    """Last start time of the report. Defaults to 1970-01-01T00:00:00Z on the first run."""
    namespace: str | None = None
    """The AGS namespace associated with the report."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SteamReportJobInfo":
        return cls(
            app_id=d.get("appId"),
            env=d.get("env"),
            id_=d.get("id"),
            last_time=d.get("lastTime"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.env is not None:
            out["env"] = self.env
        if self.id_ is not None:
            out["id"] = self.id_
        if self.last_time is not None:
            out["lastTime"] = self.last_time
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
