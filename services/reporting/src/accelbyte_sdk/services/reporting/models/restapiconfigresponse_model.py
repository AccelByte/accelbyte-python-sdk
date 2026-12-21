# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restapireportinglimit_model import RestapiReportingLimit


@dataclass(kw_only=True)
class RestapiConfigResponse:
    """Reporting service configuration for a namespace."""

    namespace: str
    """Namespace the configuration belongs to."""
    reporting_limit: RestapiReportingLimit
    updated_at: str
    """Timestamp when the configuration was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiConfigResponse":
        return cls(
            namespace=d.get("namespace"),
            reporting_limit=RestapiReportingLimit.from_dict(d["reportingLimit"])
            if d.get("reportingLimit")
            else None,
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.reporting_limit is not None:
            out["reportingLimit"] = self.reporting_limit.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
