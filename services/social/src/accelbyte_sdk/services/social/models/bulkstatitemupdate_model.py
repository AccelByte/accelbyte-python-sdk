# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkStatItemUpdate:
    """Request body for updating a stat item value using a specified update strategy."""

    additional_data: dict[str, Any] | None = None
    """Metadata to include with the stat item update event."""
    request_id: str | None = None
    """Unique identifier for this update request, used for idempotency."""
    stat_code: str
    """The stat code identifying the stat item to update."""
    update_strategy: str
    """The update strategy to apply. Valid values: `INCREMENT`, `MAX`, `MIN`, `OVERRIDE`."""
    value: float
    """The value to apply using the specified update strategy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkStatItemUpdate":
        return cls(
            additional_data=d.get("additionalData"),
            request_id=d.get("requestId"),
            stat_code=d.get("statCode"),
            update_strategy=d.get("updateStrategy"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.update_strategy is not None:
            out["updateStrategy"] = self.update_strategy
        if self.value is not None:
            out["value"] = self.value
        return out
