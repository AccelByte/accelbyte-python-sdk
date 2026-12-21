# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentAccount:
    """Stored payment account with masked details and provider type."""

    id_: str
    """Payment account id"""
    name: str
    """Payment account name, generally mask credit card number"""
    type_: str
    """Payment account type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentAccount":
        return cls(
            id_=d.get("id"),
            name=d.get("name"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.id_ is not None:
            out["id"] = self.id_
        if self.name is not None:
            out["name"] = self.name
        if self.type_ is not None:
            out["type"] = self.type_
        return out
