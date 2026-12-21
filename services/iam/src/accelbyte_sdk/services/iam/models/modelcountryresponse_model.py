# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCountryResponse:
    """Country entry with code and display name."""

    code: str
    """Country code. Format: ISO 3166-1 alpha-2."""
    name: str
    """Full display name of the country."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCountryResponse":
        return cls(
            code=d.get("code"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.name is not None:
            out["name"] = self.name
        return out
