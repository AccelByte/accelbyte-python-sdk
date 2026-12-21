# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PlatformWalletConfigUpdate:
    """A DTO object for updating item API call."""

    allowed_balance_origins: list[str] | None = None
    """Allowed balance origins, in sorted order."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PlatformWalletConfigUpdate":
        return cls(
            allowed_balance_origins=d.get("allowedBalanceOrigins", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_balance_origins is not None:
            out["allowedBalanceOrigins"] = self.allowed_balance_origins
        return out
