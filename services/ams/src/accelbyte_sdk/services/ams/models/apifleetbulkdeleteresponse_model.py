# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apifleetbulkactionerroritemresponse_model import (
    APIFleetBulkActionErrorItemResponse,
)


@dataclass(kw_only=True)
class APIFleetBulkDeleteResponse:
    """Result summary for a bulk fleet delete request."""

    errors: list[APIFleetBulkActionErrorItemResponse]
    """Fleet delete failures encountered while processing the bulk request."""
    success_count: int
    """Number of fleets deleted successfully."""
    total_count: int
    """Total number of fleets included in the bulk delete request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIFleetBulkDeleteResponse":
        return cls(
            errors=[
                APIFleetBulkActionErrorItemResponse.from_dict(x)
                for x in d.get("errors") or []
            ],
            success_count=d.get("successCount"),
            total_count=d.get("totalCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.errors is not None:
            out["errors"] = [x.to_dict() for x in self.errors]
        if self.success_count is not None:
            out["successCount"] = self.success_count
        if self.total_count is not None:
            out["totalCount"] = self.total_count
        return out
