# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ExcessStrategy:
    """Strategy for handling experience points earned beyond the final tier. Defines whether to convert excess EXP to virtual currency or discard it."""

    currency: str | None = None
    """Virtual currency for grant, required while method is CURRENCY"""
    method: str
    """Method while excess the final tier exp"""
    percent_per_exp: int | None = None
    """Percent per exp, required while method is CURRENCY"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ExcessStrategy":
        return cls(
            currency=d.get("currency"),
            method=d.get("method"),
            percent_per_exp=d.get("percentPerExp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency is not None:
            out["currency"] = self.currency
        if self.method is not None:
            out["method"] = self.method
        if self.percent_per_exp is not None:
            out["percentPerExp"] = self.percent_per_exp
        return out
