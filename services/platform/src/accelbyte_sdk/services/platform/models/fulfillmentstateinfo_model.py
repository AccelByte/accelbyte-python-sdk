# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .fulfillitemresult_model import FulfillItemResult


@dataclass(kw_only=True)
class FulfillmentStateInfo:
    """Lists of items that succeeded or failed during a fulfillment operation."""

    failed_list: list[FulfillItemResult] | None = None
    """Items that failed during the fulfillment operation."""
    success_list: list[FulfillItemResult] | None = None
    """Items that succeeded during the fulfillment operation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FulfillmentStateInfo":
        return cls(
            failed_list=[
                FulfillItemResult.from_dict(x) for x in d.get("failedList") or []
            ],
            success_list=[
                FulfillItemResult.from_dict(x) for x in d.get("successList") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.failed_list is not None:
            out["failedList"] = [x.to_dict() for x in self.failed_list]
        if self.success_list is not None:
            out["successList"] = [x.to_dict() for x in self.success_list]
        return out
