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
class ClientmodelClientV3Response:
    """OAuth 2.0 client details."""

    audiences: list[str]
    """Allowed audiences for tokens issued to this client."""
    base_uri: str
    """Base URI of the client application."""
    cimd_url: str | None = None
    client_id: str
    """OAuth client ID."""
    client_name: str
    """Human-readable name of the client."""
    client_permissions: list[AccountcommonPermission]
    """Permissions granted to this client."""
    client_platform: str
    """Target platform for this client."""
    created_at: str
    """Client creation timestamp, in ISO 8601 (RFC 3339) format."""
    description: str
    """Human-readable description of the client."""
    modified_at: str
    """Timestamp when the client was last updated. Format: ISO 8601 (RFC 3339)."""
    module_permissions: list[AccountcommonClientModulePermission] | None = None
    """Module-level permissions for this client."""
    namespace: str
    """Namespace the client belongs to."""
    oauth_access_token_expiration: int | None = None
    """Access token lifetime in the configured time unit."""
    oauth_access_token_expiration_time_unit: str | None = None
    """Time unit for the access token lifetime value."""
    oauth_client_type: str
    """OAuth client type. Valid values: Confidential, Public."""
    oauth_refresh_token_expiration: int | None = None
    """Refresh token lifetime in the configured time unit."""
    oauth_refresh_token_expiration_time_unit: str | None = None
    """Time unit for the refresh token lifetime value."""
    parent_namespace: str | None = None
    """Parent namespace for the client."""
    redirect_uri: str
    """Allowed redirect URI for OAuth callbacks."""
    registration_type: str | None = None
    roles: list[str] | None = None
    """Roles assigned to this client."""
    scopes: list[str]
    """OAuth scopes this client can request."""
    skip_login_queue: bool
    """Whether this client bypasses the login queue."""
    two_factor_enabled: bool
    """Whether two-factor authentication is required for this client."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelClientV3Response":
        return cls(
            audiences=d.get("audiences", []),
            base_uri=d.get("baseUri"),
            cimd_url=d.get("cimdUrl"),
            client_id=d.get("clientId"),
            client_name=d.get("clientName"),
            client_permissions=[
                AccountcommonPermission.from_dict(x)
                for x in d.get("clientPermissions") or []
            ],
            client_platform=d.get("clientPlatform"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            modified_at=d.get("modifiedAt"),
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
            parent_namespace=d.get("parentNamespace"),
            redirect_uri=d.get("redirectUri"),
            registration_type=d.get("registrationType"),
            roles=d.get("roles", []),
            scopes=d.get("scopes", []),
            skip_login_queue=d.get("skipLoginQueue"),
            two_factor_enabled=d.get("twoFactorEnabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.audiences is not None:
            out["audiences"] = self.audiences
        if self.base_uri is not None:
            out["baseUri"] = self.base_uri
        if self.cimd_url is not None:
            out["cimdUrl"] = self.cimd_url
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_name is not None:
            out["clientName"] = self.client_name
        if self.client_permissions is not None:
            out["clientPermissions"] = [x.to_dict() for x in self.client_permissions]
        if self.client_platform is not None:
            out["clientPlatform"] = self.client_platform
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.modified_at is not None:
            out["modifiedAt"] = self.modified_at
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
        if self.parent_namespace is not None:
            out["parentNamespace"] = self.parent_namespace
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.registration_type is not None:
            out["registrationType"] = self.registration_type
        if self.roles is not None:
            out["roles"] = self.roles
        if self.scopes is not None:
            out["scopes"] = self.scopes
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        if self.two_factor_enabled is not None:
            out["twoFactorEnabled"] = self.two_factor_enabled
        return out
