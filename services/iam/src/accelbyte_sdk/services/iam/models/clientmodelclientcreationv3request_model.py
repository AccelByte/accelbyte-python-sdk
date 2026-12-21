# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonpermission_model import AccountcommonPermission
from .accountcommonclientmodulepermission_model import (
    AccountcommonClientModulePermission,
)


@dataclass(kw_only=True)
class ClientmodelClientCreationV3Request:
    """OAuth 2.0 client creation request."""

    audiences: list[str]
    """Allowed audiences for tokens issued to this client."""
    base_uri: str
    """Base URI of the client application."""
    client_id: str
    """OAuth client ID."""
    client_name: str
    """Human-readable name for the client."""
    client_permissions: list[AccountcommonPermission] | None = None
    """Permissions granted to this client."""
    client_platform: str
    """Target platform for this client."""
    deletable: bool | None = None
    """Whether this client is deletable."""
    description: str
    """Length 0~1024"""
    module_permissions: list[AccountcommonClientModulePermission] | None = None
    """Module-level permissions for this client."""
    namespace: str
    """Namespace the client belongs to."""
    oauth_access_token_expiration: int | None = None
    """Min value 1 second, max value 86400 seconds"""
    oauth_access_token_expiration_time_unit: str | None = None
    """Valid time unit: SECONDS, MINUTES, or HOURS"""
    oauth_client_type: str
    """OAuth client type. Valid values: Confidential, Public."""
    oauth_refresh_token_expiration: int | None = None
    """Min value 1 seconds, max value 2592000 seconds"""
    oauth_refresh_token_expiration_time_unit: str | None = None
    """Valid time unit: SECONDS, MINUTES, HOURS or DAYS"""
    redirect_uri: str
    """Allowed redirect URI for OAuth callbacks."""
    scopes: list[str] | None = None
    """OAuth scopes this client can request."""
    secret: str
    """Client secret for confidential clients."""
    skip_login_queue: bool
    """Exempt this client from login queue"""
    two_factor_enabled: bool | None = None
    """Whether two-factor authentication is required for this client."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelClientCreationV3Request":
        return cls(
            audiences=d.get("audiences", []),
            base_uri=d.get("baseUri"),
            client_id=d.get("clientId"),
            client_name=d.get("clientName"),
            client_permissions=[
                AccountcommonPermission.from_dict(x)
                for x in d.get("clientPermissions") or []
            ],
            client_platform=d.get("clientPlatform"),
            deletable=d.get("deletable"),
            description=d.get("description"),
            module_permissions=[
                AccountcommonClientModulePermission.from_dict(x)
                for x in d.get("modulePermissions") or []
            ],
            namespace=d.get("namespace"),
            oauth_access_token_expiration=d.get("oauthAccessTokenExpiration"),
            oauth_access_token_expiration_time_unit=d.get(
                "oauthAccessTokenExpirationTimeUnit"
            ),
            oauth_client_type=d.get("oauthClientType"),
            oauth_refresh_token_expiration=d.get("oauthRefreshTokenExpiration"),
            oauth_refresh_token_expiration_time_unit=d.get(
                "oauthRefreshTokenExpirationTimeUnit"
            ),
            redirect_uri=d.get("redirectUri"),
            scopes=d.get("scopes", []),
            secret=d.get("secret"),
            skip_login_queue=d.get("skipLoginQueue"),
            two_factor_enabled=d.get("twoFactorEnabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.audiences is not None:
            out["audiences"] = self.audiences
        if self.base_uri is not None:
            out["baseUri"] = self.base_uri
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_name is not None:
            out["clientName"] = self.client_name
        if self.client_permissions is not None:
            out["clientPermissions"] = [x.to_dict() for x in self.client_permissions]
        if self.client_platform is not None:
            out["clientPlatform"] = self.client_platform
        if self.deletable is not None:
            out["deletable"] = self.deletable
        if self.description is not None:
            out["description"] = self.description
        if self.module_permissions is not None:
            out["modulePermissions"] = [x.to_dict() for x in self.module_permissions]
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.oauth_access_token_expiration is not None:
            out["oauthAccessTokenExpiration"] = self.oauth_access_token_expiration
        if self.oauth_access_token_expiration_time_unit is not None:
            out[
                "oauthAccessTokenExpirationTimeUnit"
            ] = self.oauth_access_token_expiration_time_unit
        if self.oauth_client_type is not None:
            out["oauthClientType"] = self.oauth_client_type
        if self.oauth_refresh_token_expiration is not None:
            out["oauthRefreshTokenExpiration"] = self.oauth_refresh_token_expiration
        if self.oauth_refresh_token_expiration_time_unit is not None:
            out[
                "oauthRefreshTokenExpirationTimeUnit"
            ] = self.oauth_refresh_token_expiration_time_unit
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.scopes is not None:
            out["scopes"] = self.scopes
        if self.secret is not None:
            out["secret"] = self.secret
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        if self.two_factor_enabled is not None:
            out["twoFactorEnabled"] = self.two_factor_enabled
        return out
