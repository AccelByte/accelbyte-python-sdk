# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelserrorresponse_model import ApimodelsErrorResponse


@dataclass(kw_only=True)
class ApimodelsUpdateItemResp:
    """Response payload describing the result of an inventory item update attempt."""

    error_details: ApimodelsErrorResponse | None = None
    slot_id: str
    """Unique identifier of the slot for the item that was updated."""
    source_item_id: str
    """Unique identifier of the source item record for the item that was updated."""
    success: bool
    """Whether the requested inventory item update completed successfully."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsUpdateItemResp":
        return cls(
            error_details=ApimodelsErrorResponse.from_dict(d["errorDetails"])
            if d.get("errorDetails")
            else None,
            slot_id=d.get("slotId"),
            source_item_id=d.get("sourceItemId"),
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_details is not None:
            out["errorDetails"] = self.error_details.to_dict()
        if self.slot_id is not None:
            out["slotId"] = self.slot_id
        if self.source_item_id is not None:
            out["sourceItemId"] = self.source_item_id
        if self.success is not None:
            out["success"] = self.success
        return out
