# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelintegrationcredentialinfo_model import ApimodelIntegrationCredentialInfo


@dataclass(kw_only=True)
class ApimodelIntegrateAppKeyValueResponse:
    accept_key_value_secure_credential_handling: bool
    """Whether the app accepts secure credential handling for the Key-Value integration."""
    app_id: str
    """Unique identifier for the Extend app."""
    credentials: ApimodelIntegrationCredentialInfo
    game_namespace: str
    """Game namespace the integration belongs to."""
    hostnames: str
    """Connection hostnames for the Key-Value cluster."""
    integration_id: str
    """Unique identifier for the integration."""
    platform_name: str
    """Cloud platform hosting the cluster, such as AWS."""
    resource_id: str
    """Unique identifier for the Key-Value cluster."""
    resource_status: str
    """Current provisioning status of the Key-Value cluster."""
    scenario: str
    """Integration scenario for the app."""
    status: str
    """Current status of the integration."""
    status_message: str
    """Human-readable message describing the current status."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelIntegrateAppKeyValueResponse":
        return cls(
            accept_key_value_secure_credential_handling=d.get(
                "acceptKeyValueSecureCredentialHandling"
            ),
            app_id=d.get("appId"),
            credentials=ApimodelIntegrationCredentialInfo.from_dict(d["credentials"])
            if d.get("credentials")
            else None,
            game_namespace=d.get("gameNamespace"),
            hostnames=d.get("hostnames"),
            integration_id=d.get("integrationId"),
            platform_name=d.get("platformName"),
            resource_id=d.get("resourceId"),
            resource_status=d.get("resourceStatus"),
            scenario=d.get("scenario"),
            status=d.get("status"),
            status_message=d.get("statusMessage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accept_key_value_secure_credential_handling is not None:
            out[
                "acceptKeyValueSecureCredentialHandling"
            ] = self.accept_key_value_secure_credential_handling
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.credentials is not None:
            out["credentials"] = self.credentials.to_dict()
        if self.game_namespace is not None:
            out["gameNamespace"] = self.game_namespace
        if self.hostnames is not None:
            out["hostnames"] = self.hostnames
        if self.integration_id is not None:
            out["integrationId"] = self.integration_id
        if self.platform_name is not None:
            out["platformName"] = self.platform_name
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.resource_status is not None:
            out["resourceStatus"] = self.resource_status
        if self.scenario is not None:
            out["scenario"] = self.scenario
        if self.status is not None:
            out["status"] = self.status
        if self.status_message is not None:
            out["statusMessage"] = self.status_message
        return out
