# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblIAPConfigInfo:
    """Xbox IAP configuration for a namespace, including Microsoft Entra credentials."""

    business_partner_cert_expired_time: str | None = None
    """Expiry time of the business partner certificate. Format: ISO 8601."""
    business_partner_cert_file_name: str | None = None
    """File name of the business partner certificate."""
    enable_clawback: bool | None = None
    """Enable XBL stream event job, will enable stream event job to sync XBL refund chargeback etc event if it's true"""
    entra_app_client_id: str | None = None
    """Microsoft Entra application client ID."""
    entra_app_client_secret: str | None = None
    """Microsoft Entra application client secret."""
    entra_tenant_id: str | None = None
    """Microsoft Entra tenant ID."""
    namespace: str
    """Game namespace."""
    password: str | None = None
    """Password for the business partner account."""
    relying_party_cert: str | None = None
    """Deprecated - relyingPartyCert"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblIAPConfigInfo":
        return cls(
            business_partner_cert_expired_time=d.get("businessPartnerCertExpiredTime"),
            business_partner_cert_file_name=d.get("businessPartnerCertFileName"),
            enable_clawback=d.get("enableClawback"),
            entra_app_client_id=d.get("entraAppClientId"),
            entra_app_client_secret=d.get("entraAppClientSecret"),
            entra_tenant_id=d.get("entraTenantId"),
            namespace=d.get("namespace"),
            password=d.get("password"),
            relying_party_cert=d.get("relyingPartyCert"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.business_partner_cert_expired_time is not None:
            out[
                "businessPartnerCertExpiredTime"
            ] = self.business_partner_cert_expired_time
        if self.business_partner_cert_file_name is not None:
            out["businessPartnerCertFileName"] = self.business_partner_cert_file_name
        if self.enable_clawback is not None:
            out["enableClawback"] = self.enable_clawback
        if self.entra_app_client_id is not None:
            out["entraAppClientId"] = self.entra_app_client_id
        if self.entra_app_client_secret is not None:
            out["entraAppClientSecret"] = self.entra_app_client_secret
        if self.entra_tenant_id is not None:
            out["entraTenantId"] = self.entra_tenant_id
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.password is not None:
            out["password"] = self.password
        if self.relying_party_cert is not None:
            out["relyingPartyCert"] = self.relying_party_cert
        return out
