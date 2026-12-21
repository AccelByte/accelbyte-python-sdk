# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIFleetBulkActionErrorItemResponse:
    """Error details for a fleet item in a bulk action response."""

    error_message: str | None = None
    """Human-readable error message for the bulk action failure."""
    error_type: str | None = None
    """Category of error returned for the bulk action failure."""
    fleet_id: str
    """Unique identifier for the fleet associated with the error."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetBulkActionErrorItemResponse":
        return cls(
            error_message=d.get("errorMessage"),
            error_type=d.get("errorType"),
            fleet_id=d.get("fleetId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.error_type is not None:
            out["errorType"] = self.error_type
        if self.fleet_id is not None:
            out["fleetId"] = self.fleet_id
        return out
