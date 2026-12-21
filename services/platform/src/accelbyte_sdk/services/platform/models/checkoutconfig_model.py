# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CheckoutConfig:
    """A DTO object for updating checkout.com config."""

    public_key: str | None = None
    """Public key, max length is 4096"""
    secret_key: str | None = None
    """Secret key, max length is 4096"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "CheckoutConfig":
        return cls(
            public_key=d.get("publicKey"),
            secret_key=d.get("secretKey"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.public_key is not None:
            out["publicKey"] = self.public_key
        if self.secret_key is not None:
            out["secretKey"] = self.secret_key
        return out
