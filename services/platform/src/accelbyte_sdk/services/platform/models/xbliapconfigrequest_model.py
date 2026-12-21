# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class XblIAPConfigRequest:
    """Configuration request for Xbox IAP integration using Microsoft Entra credentials."""

    enable_clawback: bool | None = None
    """Enable XBL stream event job, will enable stream event job to sync XBL refund chargeback etc event if it's true"""
    entra_app_client_id: str | None = None
    """Microsoft Entra application client ID."""
    entra_app_client_secret: str | None = None
    """Microsoft Entra application client secret."""
    entra_tenant_id: str | None = None
    """Microsoft Entra tenant ID."""
    relying_party_cert: str | None = None
    """Deprecated - relyingPartyCert"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "XblIAPConfigRequest":
        return cls(
            enable_clawback=d.get("enableClawback"),
            entra_app_client_id=d.get("entraAppClientId"),
            entra_app_client_secret=d.get("entraAppClientSecret"),
            entra_tenant_id=d.get("entraTenantId"),
            relying_party_cert=d.get("relyingPartyCert"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enable_clawback is not None:
            out["enableClawback"] = self.enable_clawback
        if self.entra_app_client_id is not None:
            out["entraAppClientId"] = self.entra_app_client_id
        if self.entra_app_client_secret is not None:
            out["entraAppClientSecret"] = self.entra_app_client_secret
        if self.entra_tenant_id is not None:
            out["entraTenantId"] = self.entra_tenant_id
        if self.relying_party_cert is not None:
            out["relyingPartyCert"] = self.relying_party_cert
        return out
