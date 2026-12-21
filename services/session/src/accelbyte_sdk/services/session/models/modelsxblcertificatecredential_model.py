# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsXBLCertificateCredential:
    """Xbox Live business partner certificate credential record."""

    business_partner_cert_file_bytes: str
    """Base64-encoded bytes of the Xbox Live business partner certificate file."""
    business_partner_cert_file_name: str
    """File name of the Xbox Live business partner certificate."""
    created_at: str
    """Timestamp of certificate upload. Format: ISO 8601 (RFC 3339)."""
    created_by: str
    """AccelByte user ID of the administrator who uploaded the certificate."""
    description: str | None = None
    namespace: str
    """Game namespace for this certificate."""
    updated_at: str
    """Timestamp when the certificate was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsXBLCertificateCredential":
        return cls(
            business_partner_cert_file_bytes=d.get("businessPartnerCertFileBytes"),
            business_partner_cert_file_name=d.get("businessPartnerCertFileName"),
            created_at=d.get("createdAt"),
            created_by=d.get("createdBy"),
            description=d.get("description"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.business_partner_cert_file_bytes is not None:
            out["businessPartnerCertFileBytes"] = self.business_partner_cert_file_bytes
        if self.business_partner_cert_file_name is not None:
            out["businessPartnerCertFileName"] = self.business_partner_cert_file_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.created_by is not None:
            out["createdBy"] = self.created_by
        if self.description is not None:
            out["description"] = self.description
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
