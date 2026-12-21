# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppleIAPConfigRequest:
    """Request body for creating or updating the Apple IAP configuration."""

    app_apple_id: int | None = None
    """Numeric app identifier as listed in App Store Connect."""
    bundle_id: str
    """Apple app bundle identifier."""
    issuer_id: str | None = None
    """Apple issuer ID used for authenticating IAP API requests."""
    key_id: str | None = None
    """Apple key identifier paired with the authentication key file."""
    password: str | None = None
    """App-specific shared secret for validating Apple IAP receipt notifications."""
    version: str | None = None
    """Apple IAP API version to use. Valid values: V1, V2."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppleIAPConfigRequest":
        return cls(
            app_apple_id=d.get("appAppleId"),
            bundle_id=d.get("bundleId"),
            issuer_id=d.get("issuerId"),
            key_id=d.get("keyId"),
            password=d.get("password"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_apple_id is not None:
            out["appAppleId"] = self.app_apple_id
        if self.bundle_id is not None:
            out["bundleId"] = self.bundle_id
        if self.issuer_id is not None:
            out["issuerId"] = self.issuer_id
        if self.key_id is not None:
            out["keyId"] = self.key_id
        if self.password is not None:
            out["password"] = self.password
        if self.version is not None:
            out["version"] = self.version
        return out
