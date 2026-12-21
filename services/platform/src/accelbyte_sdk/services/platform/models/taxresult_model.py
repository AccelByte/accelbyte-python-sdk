# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TaxResult:
    """Tax calculation result for a payment, including the tax amount and state."""

    enable_tax: bool | None = None
    """If enable tax"""
    formatted_tax: str | None = None
    """Human-readable formatted tax amount."""
    state: str | None = None
    """State or region used for tax calculation."""
    tax: int | None = None
    """Calculated tax amount."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TaxResult":
        return cls(
            enable_tax=d.get("enableTax"),
            formatted_tax=d.get("formattedTax"),
            state=d.get("state"),
            tax=d.get("tax"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_tax is not None:
            out["enableTax"] = self.enable_tax
        if self.formatted_tax is not None:
            out["formattedTax"] = self.formatted_tax
        if self.state is not None:
            out["state"] = self.state
        if self.tax is not None:
            out["tax"] = self.tax
        return out
