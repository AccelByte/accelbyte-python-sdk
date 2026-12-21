# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .invoicecurrencysummary_model import InvoiceCurrencySummary


@dataclass(kw_only=True)
class InvoiceSummary:
    """Aggregated invoice summary across all currencies, including total sales volume."""

    invoice_currency_summary: list[InvoiceCurrencySummary]
    """Per-currency breakdown of invoice totals."""
    total_sales_volume: int
    """Total number of units sold across all currencies."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "InvoiceSummary":
        return cls(
            invoice_currency_summary=[
                InvoiceCurrencySummary.from_dict(x)
                for x in d.get("invoiceCurrencySummary") or []
            ],
            total_sales_volume=d.get("totalSalesVolume"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.invoice_currency_summary is not None:
            out["invoiceCurrencySummary"] = [
                x.to_dict() for x in self.invoice_currency_summary
            ]
        if self.total_sales_volume is not None:
            out["totalSalesVolume"] = self.total_sales_volume
        return out
