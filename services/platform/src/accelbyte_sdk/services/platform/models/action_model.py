# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .operation_model import Operation


@dataclass(kw_only=True)
class Action:
    """Chained trade action with status tracking for a user."""

    operations: list[Operation] | None = None
    """List of trade operations executed as part of this action."""
    status: str | None = None
    """Current status of the action. Valid values: FAILED, INIT, SKIPPED, SUCCESS."""
    status_reason: str | None = None
    """Reason for the current action status, if applicable."""
    user_id: str | None = None
    """AccelByte user ID."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Action":
        return cls(
            operations=[Operation.from_dict(x) for x in d.get("operations") or []],
            status=d.get("status"),
            status_reason=d.get("statusReason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.operations is not None:
            out["operations"] = [x.to_dict() for x in self.operations]
        if self.status is not None:
            out["status"] = self.status
        if self.status_reason is not None:
            out["statusReason"] = self.status_reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
