# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOXboxBPCertValidationResponse:
    """Result of Xbox Business Partner certificate validation."""

    expiration_date: int
    """Certificate expiry timestamp, in Unix epoch milliseconds."""
    expired: bool
    """Whether the certificate has expired."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOXboxBPCertValidationResponse":
        return cls(
            expiration_date=d.get("expirationDate"),
            expired=d.get("expired"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.expiration_date is not None:
            out["expirationDate"] = self.expiration_date
        if self.expired is not None:
            out["expired"] = self.expired
        return out
