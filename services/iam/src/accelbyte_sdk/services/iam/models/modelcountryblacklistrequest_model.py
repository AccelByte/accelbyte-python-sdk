# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCountryBlacklistRequest:
    """Request to update the country blacklist."""

    blacklist: list[str]
    """List of country codes to blacklist."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCountryBlacklistRequest":
        return cls(
            blacklist=d.get("blacklist", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.blacklist is not None:
            out["blacklist"] = self.blacklist
        return out
