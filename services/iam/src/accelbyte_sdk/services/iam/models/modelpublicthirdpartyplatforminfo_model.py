# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPublicThirdPartyPlatformInfo:
    """Public configuration details for a third-party platform integration."""

    app_id: str
    """Unique identifier for the platform application."""
    client_id: str
    """OAuth client ID for the platform integration."""
    environment: str
    """Deployment environment for the platform integration."""
    is_active: bool
    """Whether this platform integration is currently active."""
    logo_url: str | None = None
    """URL of the platform logo image."""
    platform_id: str
    """Third-party platform identifier."""
    platform_name: str
    """Display name of the third-party platform."""
    token_authentication_type: str
    """Token authentication method used by the platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPublicThirdPartyPlatformInfo":
        return cls(
            app_id=d.get("AppId"),
            client_id=d.get("ClientId"),
            environment=d.get("Environment"),
            is_active=d.get("IsActive"),
            logo_url=d.get("LogoURL"),
            platform_id=d.get("PlatformId"),
            platform_name=d.get("PlatformName"),
            token_authentication_type=d.get("TokenAuthenticationType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["AppId"] = self.app_id
        if self.client_id is not None:
            out["ClientId"] = self.client_id
        if self.environment is not None:
            out["Environment"] = self.environment
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.logo_url is not None:
            out["LogoURL"] = self.logo_url
        if self.platform_id is not None:
            out["PlatformId"] = self.platform_id
        if self.platform_name is not None:
            out["PlatformName"] = self.platform_name
        if self.token_authentication_type is not None:
            out["TokenAuthenticationType"] = self.token_authentication_type
        return out
