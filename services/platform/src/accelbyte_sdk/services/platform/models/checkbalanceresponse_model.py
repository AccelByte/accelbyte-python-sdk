# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CheckBalanceResponse:
    enough_balance: bool | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CheckBalanceResponse":
        return cls(
            enough_balance=d.get("enoughBalance"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enough_balance is not None:
            out["enoughBalance"] = self.enough_balance
        return out
