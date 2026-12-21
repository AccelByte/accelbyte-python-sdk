# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OwnershipToken:
    """JWT token encoding a user's item ownership claims."""

    ownership_token: str | None = None
    """JWT token containing ownership claims for the user's items."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OwnershipToken":
        return cls(
            ownership_token=d.get("ownershipToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ownership_token is not None:
            out["ownershipToken"] = self.ownership_token
        return out
