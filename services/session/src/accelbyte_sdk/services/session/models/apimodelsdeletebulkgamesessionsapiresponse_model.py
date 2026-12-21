# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsresponsedeletebulkgamesessions_model import (
    ApimodelsResponseDeleteBulkGameSessions,
)


@dataclass(kw_only=True)
class ApimodelsDeleteBulkGameSessionsAPIResponse:
    """Outcome of a bulk game session deletion."""

    failed: list[ApimodelsResponseDeleteBulkGameSessions] | None = None
    """List of game session IDs the service failed to delete."""
    success: list[str] | None = None
    """List of game session IDs that were successfully deleted."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelsDeleteBulkGameSessionsAPIResponse":
        return cls(
            failed=[
                ApimodelsResponseDeleteBulkGameSessions.from_dict(x)
                for x in d.get("failed") or []
            ],
            success=d.get("success", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed is not None:
            out["failed"] = [x.to_dict() for x in self.failed]
        if self.success is not None:
            out["success"] = self.success
        return out
