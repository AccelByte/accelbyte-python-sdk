# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDeletionStatus:
    """Current deletion status for a user's account, including scheduled and execution dates."""

    deletion_date: str
    """Scheduled timestamp for account deletion. Format: ISO 8601."""
    deletion_status: bool
    """Whether the account is currently scheduled for deletion."""
    display_name: str
    """User's display name."""
    execution_date: str | None = None
    """Timestamp when the system executed the account deletion. Format: ISO 8601."""
    status: str
    """Current status of the deletion process. Valid values: Completed, Failed, In-Progress, Pending, Request."""
    user_id: str
    """AccelByte user ID of the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeletionStatus":
        return cls(
            deletion_date=d.get("DeletionDate"),
            deletion_status=d.get("DeletionStatus"),
            display_name=d.get("DisplayName"),
            execution_date=d.get("ExecutionDate"),
            status=d.get("Status"),
            user_id=d.get("UserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deletion_date is not None:
            out["DeletionDate"] = self.deletion_date
        if self.deletion_status is not None:
            out["DeletionStatus"] = self.deletion_status
        if self.display_name is not None:
            out["DisplayName"] = self.display_name
        if self.execution_date is not None:
            out["ExecutionDate"] = self.execution_date
        if self.status is not None:
            out["Status"] = self.status
        if self.user_id is not None:
            out["UserID"] = self.user_id
        return out
