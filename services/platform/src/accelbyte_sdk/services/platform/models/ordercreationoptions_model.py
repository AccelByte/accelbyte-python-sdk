# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OrderCreationOptions:
    """A DTO object for order creation options"""

    skip_price_validation: bool | None = None
    """Whether to skip price validation when creating this order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OrderCreationOptions":
        return cls(
            skip_price_validation=d.get("skipPriceValidation"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.skip_price_validation is not None:
            out["skipPriceValidation"] = self.skip_price_validation
        return out
