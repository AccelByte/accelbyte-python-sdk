# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOS2SDataRequestSummary:
    """Summary of a personal data request status and download URL for server-to-server use."""

    failed_message: str | None = None
    """Error message describing the cause of failure. Present only when the request has failed."""
    status: str
    """Current status of the data request. Valid values: Canceled, Completed, Failed, In-Progress, Pending."""
    url: str | None = None
    """Download URL for the data package. Present only when the request has completed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOS2SDataRequestSummary":
        return cls(
            failed_message=d.get("failedMessage"),
            status=d.get("status"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed_message is not None:
            out["failedMessage"] = self.failed_message
        if self.status is not None:
            out["status"] = self.status
        if self.url is not None:
            out["url"] = self.url
        return out
