# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TicketDynamicInfo:
    """Dynamic availability information for a ticket."""

    available_sale_count: int
    """The available sale count, -1 means UNLIMITED"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TicketDynamicInfo":
        return cls(
            available_sale_count=d.get("availableSaleCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.available_sale_count is not None:
            out["availableSaleCount"] = self.available_sale_count
        return out
