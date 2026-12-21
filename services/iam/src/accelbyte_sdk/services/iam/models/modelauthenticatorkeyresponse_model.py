# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelAuthenticatorKeyResponse:
    """TOTP authenticator setup response with secret key and provisioning URI."""

    secret_key: str
    """Base32-encoded TOTP secret key."""
    uri: str
    """OTP provisioning URI for QR code generation."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelAuthenticatorKeyResponse":
        return cls(
            secret_key=d.get("secretKey"),
            uri=d.get("uri"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.secret_key is not None:
            out["secretKey"] = self.secret_key
        if self.uri is not None:
            out["uri"] = self.uri
        return out
