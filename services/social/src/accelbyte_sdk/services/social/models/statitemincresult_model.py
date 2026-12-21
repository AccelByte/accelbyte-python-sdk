# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatItemIncResult:
    """Result of a stat item increment operation."""

    current_value: float
    """The stat item's value after applying the increment."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatItemIncResult":
        return cls(
            current_value=d.get("currentValue"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_value is not None:
            out["currentValue"] = self.current_value
        return out
