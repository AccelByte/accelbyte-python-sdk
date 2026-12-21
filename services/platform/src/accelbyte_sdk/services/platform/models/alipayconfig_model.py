# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AliPayConfig:
    """A DTO object for updating alipay config."""

    app_id: str | None = None
    """Alipay application ID."""
    private_key: str | None = None
    """RSA private key for signing Alipay API requests."""
    public_key: str | None = None
    """Alipay public key for verifying API responses."""
    return_url: str | None = None
    """URL to redirect the user to after Alipay payment completion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AliPayConfig":
        return cls(
            app_id=d.get("appId"),
            private_key=d.get("privateKey"),
            public_key=d.get("publicKey"),
            return_url=d.get("returnUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.private_key is not None:
            out["privateKey"] = self.private_key
        if self.public_key is not None:
            out["publicKey"] = self.public_key
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        return out
