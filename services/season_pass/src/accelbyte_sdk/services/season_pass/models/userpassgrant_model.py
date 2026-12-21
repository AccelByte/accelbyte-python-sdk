# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UserPassGrant:
    """A DTO object for granting user pass."""

    pass_code: str | None = None
    """Pass code, required if passItemId null"""
    pass_item_id: str | None = None
    """Unique identifier of the ecommerce item for this pass. Required when pass code is not provided; ignored when pass code is present."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UserPassGrant":
        return cls(
            pass_code=d.get("passCode"),
            pass_item_id=d.get("passItemId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.pass_code is not None:
            out["passCode"] = self.pass_code
        if self.pass_item_id is not None:
            out["passItemId"] = self.pass_item_id
        return out
