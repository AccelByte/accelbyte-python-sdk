# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkStatOperationResult:
    """Result of a single stat item operation within a bulk request."""

    details: dict[str, Any] | None = None
    """Error or diagnostic details when the operation fails."""
    request_id: str | None = None
    """The request ID from the original update request."""
    stat_code: str | None = None
    """The stat code associated with this operation."""
    success: bool | None = None
    """Whether the operation completed successfully."""
    user_id: str | None = None
    """AccelByte user ID associated with this operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatOperationResult":
        return cls(
            details=d.get("details"),
            request_id=d.get("requestId"),
            stat_code=d.get("statCode"),
            success=d.get("success"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.details is not None:
            out["details"] = self.details
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.success is not None:
            out["success"] = self.success
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
