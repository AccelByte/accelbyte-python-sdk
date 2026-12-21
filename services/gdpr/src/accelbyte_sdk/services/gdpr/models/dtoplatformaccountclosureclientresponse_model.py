# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DTOPlatformAccountClosureClientResponse:
    """Platform account closure client configuration, including platform-specific credentials and metadata."""

    bp_cert_expire_at: int | None = None
    """Xbox Business Partner certificate expiry timestamp, in Unix epoch milliseconds."""
    bp_cert_file_name: str | None = None
    """Name of the Xbox Business Partner certificate file."""
    client_id: str | None = None
    """PSN client ID used for account closure."""
    namespace: str
    """Namespace the account closure configuration belongs to."""
    platform: str
    """Platform identifier for this configuration, such as steamnetwork, xbox, or psn."""
    publisher_key: str | None = None
    """Steam publisher key used for account closure."""
    sandbox_id: str | None = None
    """Xbox sandbox ID used for account closure."""
    secret: str | None = None
    """PSN client secret used for account closure."""
    updated_at: int
    """Timestamp when this configuration was last updated (Unix epoch milliseconds)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "DTOPlatformAccountClosureClientResponse":
        return cls(
            bp_cert_expire_at=d.get("bpCertExpireAt"),
            bp_cert_file_name=d.get("bpCertFileName"),
            client_id=d.get("clientId"),
            namespace=d.get("namespace"),
            platform=d.get("platform"),
            publisher_key=d.get("publisherKey"),
            sandbox_id=d.get("sandboxId"),
            secret=d.get("secret"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.bp_cert_expire_at is not None:
            out["bpCertExpireAt"] = self.bp_cert_expire_at
        if self.bp_cert_file_name is not None:
            out["bpCertFileName"] = self.bp_cert_file_name
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform is not None:
            out["platform"] = self.platform
        if self.publisher_key is not None:
            out["publisherKey"] = self.publisher_key
        if self.sandbox_id is not None:
            out["sandboxId"] = self.sandbox_id
        if self.secret is not None:
            out["secret"] = self.secret
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
