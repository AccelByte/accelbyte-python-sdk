# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformRewardCurrency:
    """Currency details for a platform reward."""

    currency_code: str
    """Currency code, alphabet uppercase"""
    namespace: str
    """Namespace, allowed values: game namespace or publisher namespace"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformRewardCurrency":
        return cls(
            currency_code=d.get("currencyCode"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.currency_code is not None:
            out["currencyCode"] = self.currency_code
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
