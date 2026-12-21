# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelsBulkSaveItemError:
    """Error details for a single item in a bulk save response."""

    error_code: int
    """Application-specific error code returned for the failed bulk save item."""
    error_message: str
    """Human-readable explanation of why the bulk save item failed."""
    slot_id: str
    """Unique identifier for the slot referenced by the failed bulk save item."""
    source_item_id: str
    """Unique identifier for the source item referenced by the failed bulk save item."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsBulkSaveItemError":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        return out
