# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelIntegrationListItem:
    app_id: str
    """Unique identifier for the Extend app."""
    app_name: str
    """Name of the Extend app."""
    created_at: str
    """Timestamp when the integration was created. Format: ISO 8601 (RFC 3339)."""
    game_namespace: str
    """Game namespace the integration belongs to."""
    integration_id: str
    """Unique identifier for the integration."""
    resource_id: str
    """Unique identifier for the integrated cluster."""
    scenario: str
    """Integration scenario for the app."""
    status: str
    """Current status of the integration."""
    status_message: str
    """Human-readable message describing the current status."""
    studio_name: str
    """Studio namespace the integration belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelIntegrationListItem":
        return cls(
            app_id=d.get("appId"),
            app_name=d.get("appName"),
            created_at=d.get("createdAt"),
            game_namespace=d.get("gameNamespace"),
            integration_id=d.get("integrationId"),
            resource_id=d.get("resourceId"),
            scenario=d.get("scenario"),
            status=d.get("status"),
            status_message=d.get("statusMessage"),
            studio_name=d.get("studioName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.game_namespace is not None:
            out["gameNamespace"] = self.game_namespace
        if self.integration_id is not None:
            out["integrationId"] = self.integration_id
        if self.resource_id is not None:
            out["resourceId"] = self.resource_id
        if self.scenario is not None:
            out["scenario"] = self.scenario
        if self.status is not None:
            out["status"] = self.status
        if self.status_message is not None:
            out["statusMessage"] = self.status_message
        if self.studio_name is not None:
            out["studioName"] = self.studio_name
        return out
