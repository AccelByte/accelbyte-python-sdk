# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AvailableComparison:
    """Comparison operator and its display text for use in predicate evaluation."""

    comparison: str | None = None
    """Available comparison"""
    text: str | None = None
    """Comparison text"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AvailableComparison":
        return cls(
            comparison=d.get("comparison"),
            text=d.get("text"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.comparison is not None:
            out["comparison"] = self.comparison
        if self.text is not None:
            out["text"] = self.text
        return out
