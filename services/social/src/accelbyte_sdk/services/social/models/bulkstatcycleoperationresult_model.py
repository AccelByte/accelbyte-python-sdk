# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkStatCycleOperationResult:
    """Result of a single stat cycle operation within a bulk request."""

    cycle_id: str | None = None
    """Unique identifier for the stat cycle."""
    details: dict[str, Any] | None = None
    """Error or diagnostic details when the operation fails."""
    stat_code: str | None = None
    """The stat code associated with this operation."""
    success: bool | None = None
    """Whether the operation completed successfully."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatCycleOperationResult":
        return cls(
            cycle_id=d.get("cycleId"),
            details=d.get("details"),
            stat_code=d.get("statCode"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cycle_id is not None:
            out["cycleId"] = self.cycle_id
        if self.details is not None:
            out["details"] = self.details
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.success is not None:
            out["success"] = self.success
        return out
