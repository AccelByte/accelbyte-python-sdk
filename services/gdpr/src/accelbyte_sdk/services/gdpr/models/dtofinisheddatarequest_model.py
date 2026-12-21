# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOFinishedDataRequest:
    """Completed or failed personal data request with request metadata and status."""

    data_expiration_date: str | None = None
    """Date when the generated data package expires, 28 days after the completion date. Present only when the request has completed. Format: ISO 8601."""
    failed_message: str | None = None
    """Error message describing the cause of failure. Present only when the request has failed."""
    finished_date: str
    """Timestamp when the service completed processing the data request. Format: ISO 8601."""
    request_date: str
    """Timestamp of the data request submission. Format: ISO 8601."""
    request_id: str
    """Unique identifier of the personal data request."""
    status: str
    """Current status of the data request. Valid values: Completed, Failed."""
    user_id: str
    """AccelByte user ID of the requesting user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOFinishedDataRequest":
        return cls(
            data_expiration_date=d.get("dataExpirationDate"),
            failed_message=d.get("failedMessage"),
            finished_date=d.get("finishedDate"),
            request_date=d.get("requestDate"),
            request_id=d.get("requestId"),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data_expiration_date is not None:
            out["dataExpirationDate"] = self.data_expiration_date
        if self.failed_message is not None:
            out["failedMessage"] = self.failed_message
        if self.finished_date is not None:
            out["finishedDate"] = self.finished_date
        if self.request_date is not None:
            out["requestDate"] = self.request_date
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
