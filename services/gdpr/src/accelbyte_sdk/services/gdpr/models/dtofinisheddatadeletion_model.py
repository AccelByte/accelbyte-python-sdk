# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOFinishedDataDeletion:
    """Completed or failed account deletion request with its status and timestamps."""

    failed_message: str | None = None
    """Error message describing the cause of failure. Present only when the request has failed."""
    finished_date: str
    """Finished deletion date"""
    request_date: str
    """Request deletion date"""
    status: str
    """Current status of the deletion request. Valid values: Completed, Failed."""
    user_id: str
    """AccelByte user ID of the deleted account. The system anonymizes this field automatically 7 days after successful deletion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOFinishedDataDeletion":
        return cls(
            failed_message=d.get("failedMessage"),
            finished_date=d.get("finishedDate"),
            request_date=d.get("requestDate"),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed_message is not None:
            out["failedMessage"] = self.failed_message
        if self.finished_date is not None:
            out["finishedDate"] = self.finished_date
        if self.request_date is not None:
            out["requestDate"] = self.request_date
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
