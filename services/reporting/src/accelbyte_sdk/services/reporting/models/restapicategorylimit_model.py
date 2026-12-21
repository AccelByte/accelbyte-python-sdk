# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiCategoryLimit:
    """Max report count per ticket for a report category."""

    extension_category: str | None = None
    """Extension sub-category this limit applies to, if any."""
    max_report_per_ticket: int
    """Must between 1 to 2147483647"""
    name: str
    """Report category name this limit applies to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiCategoryLimit":
        return cls(
            extension_category=d.get("extensionCategory"),
            max_report_per_ticket=d.get("maxReportPerTicket"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.max_report_per_ticket is not None:
            out["maxReportPerTicket"] = self.max_report_per_ticket
        if self.name is not None:
            out["name"] = self.name
        return out
