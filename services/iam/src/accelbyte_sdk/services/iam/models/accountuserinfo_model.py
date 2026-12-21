# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountUserInfo:
    """User identity information."""

    country: str | None = None
    """Country code. Format: ISO 3166-1 alpha-2."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountUserInfo":
        return cls(
            country=d.get("country"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.country is not None:
            out["country"] = self.country
        return out
