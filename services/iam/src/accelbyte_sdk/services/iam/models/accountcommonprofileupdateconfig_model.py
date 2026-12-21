# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonProfileUpdateConfig:
    """Configuration controlling how often users can update their profile."""

    minimum_allowed_interval: int | None = None
    """Max value is 366*24=8784 hours"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonProfileUpdateConfig":
        return cls(
            minimum_allowed_interval=d.get("minimumAllowedInterval"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.minimum_allowed_interval is not None:
            out["minimumAllowedInterval"] = self.minimum_allowed_interval
        return out
