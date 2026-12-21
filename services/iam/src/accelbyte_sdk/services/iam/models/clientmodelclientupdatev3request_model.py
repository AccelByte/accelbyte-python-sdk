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
class ClientmodelClientUpdateV3Request:
    """OAuth 2.0 client update request."""

    audiences: list[str] | None = None
    """Allowed audiences for tokens issued to this client."""
    base_uri: str | None = None
    """Base URI of the client application."""
    client_name: str | None = None
    """Updated human-readable name for the client."""
    client_permissions: list[AccountcommonPermission] | None = None
    """Updated permissions granted to this client."""
    client_platform: str
    """Target platform for this client."""
    deletable: bool | None = None
    """Whether this client is deletable."""
    description: str
    """Length 0~1024"""
    module_permissions: list[AccountcommonClientModulePermission] | None = None
    """Updated module-level permissions for this client."""
    namespace: str | None = None
    """DEPRECATED, this field is no longer used"""
    oauth_access_token_expiration: int | None = None
    """Min value 1 second, max value 86400 seconds"""
    oauth_access_token_expiration_time_unit: str | None = None
    """Valid time unit: SECONDS, MINUTES, or HOURS. Default is SECONDS"""
    oauth_refresh_token_expiration: int | None = None
    """Min value 1 seconds, max value 2592000 seconds"""
    oauth_refresh_token_expiration_time_unit: str | None = None
    """Valid time unit: SECONDS, MINUTES, HOURS or DAYS. Default is MINUTES"""
    redirect_uri: str | None = None
    """Updated redirect URI for OAuth callbacks."""
    scopes: list[str] | None = None
    """OAuth scopes this client can request."""
    skip_login_queue: bool | None = None
    """Exempt this client from login queue"""
    two_factor_enabled: bool | None = None
    """Whether two-factor authentication is required for this client."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ClientmodelClientUpdateV3Request":
        return cls(
            audiences=d.get("audiences", []),
            base_uri=d.get("baseUri"),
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
            oauth_refresh_token_expiration=d.get("oauthRefreshTokenExpiration"),
            oauth_refresh_token_expiration_time_unit=d.get(
                "oauthRefreshTokenExpirationTimeUnit"
            ),
            redirect_uri=d.get("redirectUri"),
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
        if self.skip_login_queue is not None:
            out["skipLoginQueue"] = self.skip_login_queue
        if self.two_factor_enabled is not None:
            out["twoFactorEnabled"] = self.two_factor_enabled
        return out
