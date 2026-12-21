# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CreditRequest:
    """A DTO for wallet's credit"""

    amount: int
    """Amount of currency to credit, in the smallest currency unit."""
    expire_at: str | None = None
    """This amount expire time, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"""
    metadata: dict[str, Any] | None = None
    """Additional metadata to associate with the credit transaction."""
    origin: str | None = None
    """Balance origin, which determines the wallet type. Defaults to System."""
    reason: str | None = None
    """Reason, max length is 127"""
    source: str | None = None
    """Source, default is OTHER"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CreditRequest":
        return cls(
            amount=d.get("amount"),
            expire_at=d.get("expireAt"),
            metadata=d.get("metadata"),
            origin=d.get("origin"),
            reason=d.get("reason"),
            source=d.get("source"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.amount is not None:
            out["amount"] = self.amount
        if self.expire_at is not None:
            out["expireAt"] = self.expire_at
        if self.metadata is not None:
            out["metadata"] = self.metadata
        if self.origin is not None:
            out["origin"] = self.origin
        if self.reason is not None:
            out["reason"] = self.reason
        if self.source is not None:
            out["source"] = self.source
        return out
