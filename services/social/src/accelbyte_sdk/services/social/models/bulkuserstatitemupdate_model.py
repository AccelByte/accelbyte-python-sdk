# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BulkUserStatItemUpdate:
    """Request body for updating a stat item value for a specific user."""

    additional_data: dict[str, Any] | None = None
    """Metadata to include with the update event."""
    additional_key: str | None = None
    """Secondary key to distinguish stat items sharing the same stat code, for example a character identifier."""
    request_id: str | None = None
    """Client-supplied idempotency key for this update request."""
    stat_code: str
    """The stat code associated with this operation."""
    update_strategy: str
    """The update strategy to apply. Valid values: `INCREMENT`, `MAX`, `MIN`, `OVERRIDE`."""
    user_id: str
    """AccelByte user ID associated with this operation."""
    value: float
    """The new value to apply according to the chosen update strategy."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BulkUserStatItemUpdate":
        return cls(
            additional_data=d.get("additionalData"),
            additional_key=d.get("additionalKey"),
            request_id=d.get("requestId"),
            stat_code=d.get("statCode"),
            update_strategy=d.get("updateStrategy"),
            user_id=d.get("userId"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data
        if self.additional_key is not None:
            out["additionalKey"] = self.additional_key
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.update_strategy is not None:
            out["updateStrategy"] = self.update_strategy
        if self.user_id is not None:
            out["userId"] = self.user_id
        if self.value is not None:
            out["value"] = self.value
        return out
