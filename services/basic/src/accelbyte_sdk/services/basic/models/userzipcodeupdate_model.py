# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserZipCodeUpdate:
    """Request body for updating a user's postal ZIP code."""

    zip_code: str
    """Zip code, accept alphabet and numeric string default"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserZipCodeUpdate":
        return cls(
            zip_code=d.get("zipCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.zip_code is not None:
            out["zipCode"] = self.zip_code
        return out
