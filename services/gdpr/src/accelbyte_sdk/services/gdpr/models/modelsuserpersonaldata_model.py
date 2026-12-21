# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUserPersonalData:
    """Personal data request record for the current user, including request status and download URL expiry date."""

    data_expiration_date: str
    """Timestamp when the personal data download URL expires. Format: ISO 8601."""
    request_date: str
    """Timestamp of the personal data request submission. Format: ISO 8601."""
    status: str
    """Status of the personal data request. Valid values: Canceled, Completed, Failed, In-Progress, Pending."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUserPersonalData":
        return cls(
            data_expiration_date=d.get("DataExpirationDate"),
            request_date=d.get("RequestDate"),
            status=d.get("Status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data_expiration_date is not None:
            out["DataExpirationDate"] = self.data_expiration_date
        if self.request_date is not None:
            out["RequestDate"] = self.request_date
        if self.status is not None:
            out["Status"] = self.status
        return out
