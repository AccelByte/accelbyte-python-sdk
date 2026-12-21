# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsQueueStatusResponse:
    """Current login queue activity and capacity metrics for a namespace."""

    is_active: bool
    """Whether the login queue is currently active for the namespace."""
    logged_user_count: int
    """Number of users who are currently logged in."""
    login_rps: int
    """Current login throughput in requests per second."""
    namespace: str
    """Namespace the queue status belongs to."""
    queue_count: int
    """Number of users currently waiting in the login queue."""
    rejected_login_count: int
    """Number of distinct users rejected by the unsubscribed-studio login cap in the last 24 hours."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsQueueStatusResponse":
        return cls(
            is_active=d.get("isActive"),
            logged_user_count=d.get("loggedUserCount"),
            login_rps=d.get("loginRPS"),
            namespace=d.get("namespace"),
            queue_count=d.get("queueCount"),
            rejected_login_count=d.get("rejectedLoginCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.logged_user_count is not None:
            out["loggedUserCount"] = self.logged_user_count
        if self.login_rps is not None:
            out["loginRPS"] = self.login_rps
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.queue_count is not None:
            out["queueCount"] = self.queue_count
        if self.rejected_login_count is not None:
            out["rejectedLoginCount"] = self.rejected_login_count
        return out
