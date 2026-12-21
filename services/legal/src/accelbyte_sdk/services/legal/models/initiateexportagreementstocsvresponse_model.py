# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class InitiateExportAgreementsToCSVResponse:
    """Response returned when initiating an export of user agreements to CSV."""

    export_id: str
    """Export Id is a combination of request timestamp, start time and end time."""
    processing: bool
    """Processing the export"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "InitiateExportAgreementsToCSVResponse":
        return cls(
            export_id=d.get("exportId"),
            processing=d.get("processing"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.export_id is not None:
            out["exportId"] = self.export_id
        if self.processing is not None:
            out["processing"] = self.processing
        return out
