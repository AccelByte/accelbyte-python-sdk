# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountcodeinfo_model import DiscountCodeInfo


@dataclass(kw_only=True)
class DiscountCodeDeductionDetail:
    """Breakdown of deductions applied through discount codes, including amount and percentage splits."""

    discount_amount_codes: list[DiscountCodeInfo] | None = None
    """Used discount amount codes"""
    discount_percentage_codes: list[DiscountCodeInfo] | None = None
    """Used discount percentage codes"""
    total_amount_deduction: int | None = None
    """Total deduction by amount"""
    total_deduction: int | None = None
    """Total monetary deduction applied from all discount codes."""
    total_percentage_deduction: int | None = None
    """Total deduction by percentage"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DiscountCodeDeductionDetail":
        return cls(
            discount_amount_codes=[
                DiscountCodeInfo.from_dict(x)
                for x in d.get("discountAmountCodes") or []
            ],
            discount_percentage_codes=[
                DiscountCodeInfo.from_dict(x)
                for x in d.get("discountPercentageCodes") or []
            ],
            total_amount_deduction=d.get("totalAmountDeduction"),
            total_deduction=d.get("totalDeduction"),
            total_percentage_deduction=d.get("totalPercentageDeduction"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.discount_amount_codes is not None:
            out["discountAmountCodes"] = [
                x.to_dict() for x in self.discount_amount_codes
            ]
        if self.discount_percentage_codes is not None:
            out["discountPercentageCodes"] = [
                x.to_dict() for x in self.discount_percentage_codes
            ]
        if self.total_amount_deduction is not None:
            out["totalAmountDeduction"] = self.total_amount_deduction
        if self.total_deduction is not None:
            out["totalDeduction"] = self.total_deduction
        if self.total_percentage_deduction is not None:
            out["totalPercentageDeduction"] = self.total_percentage_deduction
        return out
