# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiUpdateTicketResolutionsRequest:
    """Request to update a ticket's resolution status."""

    notes: str
    """Notes about the resolution status, max 280 chars."""
    status: str
    """Ticket status is open, closed, auto moderated"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiUpdateTicketResolutionsRequest":
        return cls(
            notes=d.get("notes"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.notes is not None:
            out["notes"] = self.notes
        if self.status is not None:
            out["status"] = self.status
        return out
