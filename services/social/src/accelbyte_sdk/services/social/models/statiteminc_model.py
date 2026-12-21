# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StatItemInc:
    """Request body for incrementing a single stat item value."""

    inc: float | None = None
    """Amount to increment the stat item value by."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StatItemInc":
        return cls(
            inc=d.get("inc"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.inc is not None:
            out["inc"] = self.inc
        return out
