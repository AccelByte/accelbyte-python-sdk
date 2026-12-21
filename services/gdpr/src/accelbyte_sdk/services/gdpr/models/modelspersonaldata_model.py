# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPersonalData:
    """Personal data request record for a user, including request status and per-service results."""

    data_expiration_date: str
    """Timestamp when the personal data download URL expires. Format: ISO 8601."""
    display_name: str
    """User's display name."""
    request_date: str
    """Timestamp of the personal data request submission. Format: ISO 8601."""
    service_errors: dict[str, str]
    """Map of service names to error messages encountered during data retrieval."""
    service_statuses: dict[str, str]
    """Map of service names to their data retrieval status."""
    status: str
    """Status of the personal data request. Valid values: Canceled, Completed, Failed, In-Progress, Pending."""
    user_id: str
    """AccelByte user ID of the account."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPersonalData":
        return cls(
            data_expiration_date=d.get("DataExpirationDate"),
            display_name=d.get("DisplayName"),
            request_date=d.get("RequestDate"),
            service_errors=d.get("ServiceErrors"),
            service_statuses=d.get("ServiceStatuses"),
            status=d.get("Status"),
            user_id=d.get("UserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data_expiration_date is not None:
            out["DataExpirationDate"] = self.data_expiration_date
        if self.display_name is not None:
            out["DisplayName"] = self.display_name
        if self.request_date is not None:
            out["RequestDate"] = self.request_date
        if self.service_errors is not None:
            out["ServiceErrors"] = self.service_errors
        if self.service_statuses is not None:
            out["ServiceStatuses"] = self.service_statuses
        if self.status is not None:
            out["Status"] = self.status
        if self.user_id is not None:
            out["UserID"] = self.user_id
        return out
