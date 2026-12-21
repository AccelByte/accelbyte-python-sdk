# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOPlatformAccountClosureClientRequest:
    """Platform-specific credentials for configuring account closure. Required fields vary by platform."""

    bp_cert: str | None = None
    """Required for xbox"""
    bp_cert_file_name: str | None = None
    """Required for xbox"""
    client_id: str | None = None
    """Required for psn"""
    password: str | None = None
    """Required for xbox"""
    publisher_key: str | None = None
    """Required for steam"""
    sandbox_id: str | None = None
    """Required for xbox"""
    secret: str | None = None
    """Required for psn"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOPlatformAccountClosureClientRequest":
        return cls(
            bp_cert=d.get("bpCert"),
            bp_cert_file_name=d.get("bpCertFileName"),
            client_id=d.get("clientId"),
            password=d.get("password"),
            publisher_key=d.get("publisherKey"),
            sandbox_id=d.get("sandboxId"),
            secret=d.get("secret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bp_cert is not None:
            out["bpCert"] = self.bp_cert
        if self.bp_cert_file_name is not None:
            out["bpCertFileName"] = self.bp_cert_file_name
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.password is not None:
            out["password"] = self.password
        if self.publisher_key is not None:
            out["publisherKey"] = self.publisher_key
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        if self.secret is not None:
            out["secret"] = self.secret
        return out
