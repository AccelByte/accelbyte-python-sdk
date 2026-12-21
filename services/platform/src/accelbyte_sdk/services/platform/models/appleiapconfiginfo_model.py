# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AppleIAPConfigInfo:
    """Apple IAP configuration for a namespace, including app credentials and API version."""

    app_apple_id: int | None = None
    """Numeric app identifier as listed in App Store Connect."""
    auth_key_file_name: str | None = None
    """Filename of the private key file used to authenticate Apple IAP API requests."""
    bundle_id: str | None = None
    """Apple app bundle identifier."""
    issuer_id: str | None = None
    """Apple issuer id"""
    key_id: str | None = None
    """Apple key id"""
    namespace: str
    """Game namespace"""
    password: str | None = None
    """App-specific shared secret for validating receipt notifications from Apple."""
    version: str | None = None
    """Apple IAP API version. V2 supports subscription validation; V1 does not."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AppleIAPConfigInfo":
        return cls(
            app_apple_id=d.get("appAppleId"),
            auth_key_file_name=d.get("authKeyFileName"),
            bundle_id=d.get("bundleId"),
            issuer_id=d.get("issuerId"),
            key_id=d.get("keyId"),
            namespace=d.get("namespace"),
            password=d.get("password"),
            version=d.get("version"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_apple_id is not None:
            out["appAppleId"] = self.app_apple_id
        if self.auth_key_file_name is not None:
            out["authKeyFileName"] = self.auth_key_file_name
        if self.bundle_id is not None:
            out["bundleId"] = self.bundle_id
        if self.issuer_id is not None:
            out["issuerId"] = self.issuer_id
        if self.key_id is not None:
            out["keyId"] = self.key_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.password is not None:
            out["password"] = self.password
        if self.version is not None:
            out["version"] = self.version
        return out
