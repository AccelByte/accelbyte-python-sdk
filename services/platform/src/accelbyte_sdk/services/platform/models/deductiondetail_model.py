# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .discountcodedeductiondetail_model import DiscountCodeDeductionDetail


@dataclass(kw_only=True)
class DeductionDetail:
    """Details of a deduction applied to an order, including the type and discount information."""

    deduction_type: str | None = None
    """Deduction type, currently only support discount code"""
    discount_code_deduction_detail: DiscountCodeDeductionDetail | None = None
    """Deduction details specific to the applied discount code."""
    discount_provider_name: str | None = None
    """Name of the discount provider that issued the code."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DeductionDetail":
        return cls(
            deduction_type=d.get("deductionType"),
            discount_code_deduction_detail=DiscountCodeDeductionDetail.from_dict(
                d["discountCodeDeductionDetail"]
            )
            if d.get("discountCodeDeductionDetail")
            else None,
            discount_provider_name=d.get("discountProviderName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.deduction_type is not None:
            out["deductionType"] = self.deduction_type
        if self.discount_code_deduction_detail is not None:
            out[
                "discountCodeDeductionDetail"
            ] = self.discount_code_deduction_detail.to_dict()
        if self.discount_provider_name is not None:
            out["discountProviderName"] = self.discount_provider_name
        return out
