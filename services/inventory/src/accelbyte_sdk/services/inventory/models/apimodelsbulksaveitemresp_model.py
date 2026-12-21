# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsbulksaveitemerror_model import ApimodelsBulkSaveItemError
from .apimodelsitemresp_model import ApimodelsItemResp


@dataclass(kw_only=True)
class ApimodelsBulkSaveItemResp:
    """Result entry for a single item in a bulk save response."""

    error_details: ApimodelsBulkSaveItemError | None = None
    item: ApimodelsItemResp | None = None
    success: bool
    """Whether this bulk save item stores successfully."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsBulkSaveItemResp":
        return cls(
            error_details=ApimodelsBulkSaveItemError.from_dict(d["errorDetails"])
            if d.get("errorDetails")
            else None,
            item=ApimodelsItemResp.from_dict(d["item"]) if d.get("item") else None,
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_details is not None:
            out["errorDetails"] = self.error_details.to_dict()
        if self.item is not None:
            out["item"] = self.item.to_dict()
        if self.success is not None:
            out["success"] = self.success
        return out
