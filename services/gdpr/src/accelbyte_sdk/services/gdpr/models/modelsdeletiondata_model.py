# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsDeletionData:
    """Account deletion request record with user identity and request status."""

    display_name: str
    """User's display name at the time of the deletion request."""
    request_date: str
    """Timestamp of the deletion request submission. Format: ISO 8601."""
    status: str
    """Current status of the deletion request. Valid values: Completed, Failed, In-Progress, Pending, Request."""
    unique_display_name: str
    """User's unique display name at the time of the deletion request."""
    user_id: str
    """AccelByte user ID of the account submitted for deletion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsDeletionData":
        return cls(
            display_name=d.get("DisplayName"),
            request_date=d.get("RequestDate"),
            status=d.get("Status"),
            unique_display_name=d.get("UniqueDisplayName"),
            user_id=d.get("UserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["DisplayName"] = self.display_name
        if self.request_date is not None:
            out["RequestDate"] = self.request_date
        if self.status is not None:
            out["Status"] = self.status
        if self.unique_display_name is not None:
            out["UniqueDisplayName"] = self.unique_display_name
        if self.user_id is not None:
            out["UserID"] = self.user_id
        return out
