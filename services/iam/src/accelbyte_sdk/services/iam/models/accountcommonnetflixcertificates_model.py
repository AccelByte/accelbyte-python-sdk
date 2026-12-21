# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AccountcommonNetflixCertificates:
    """Netflix platform certificate configuration."""

    encrypted_private_key: str
    """Encrypted private key used for Netflix platform authentication."""
    encrypted_private_key_name: str
    """Name of the encrypted private key file."""
    public_certificate: str
    """Public certificate for Netflix platform authentication."""
    public_certificate_name: str
    """Name of the public certificate file."""
    root_certificate: str
    """Root certificate authority for Netflix platform authentication."""
    root_certificate_name: str
    """Name of the root certificate file."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AccountcommonNetflixCertificates":
        return cls(
            encrypted_private_key=d.get("encryptedPrivateKey"),
            encrypted_private_key_name=d.get("encryptedPrivateKeyName"),
            public_certificate=d.get("publicCertificate"),
            public_certificate_name=d.get("publicCertificateName"),
            root_certificate=d.get("rootCertificate"),
            root_certificate_name=d.get("rootCertificateName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.encrypted_private_key is not None:
            out["encryptedPrivateKey"] = self.encrypted_private_key
        if self.encrypted_private_key_name is not None:
            out["encryptedPrivateKeyName"] = self.encrypted_private_key_name
        if self.public_certificate is not None:
            out["publicCertificate"] = self.public_certificate
        if self.public_certificate_name is not None:
            out["publicCertificateName"] = self.public_certificate_name
        if self.root_certificate is not None:
            out["rootCertificate"] = self.root_certificate
        if self.root_certificate_name is not None:
            out["rootCertificateName"] = self.root_certificate_name
        return out
