# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonjwtban_model import AccountcommonJWTBan
from .accountcommonnamespacerole_model import AccountcommonNamespaceRole
from .accountcommonpermission_model import AccountcommonPermission


@dataclass(kw_only=True)
class OauthmodelTokenWithDeviceCookieResponse:
    """OAuth token response with device cookie, containing the access token, refresh token, and user claims."""

    access_token: str
    """JWT access token for authenticating requests."""
    auth_trust_id: str | None = None
    """Authentication Trust Id for device cookie validation. Only exist when login using grant_type=password and no existing Auth-Trust-Id given from request header"""
    bans: list[AccountcommonJWTBan] | None = None
    """List of active ban records for the user. Only present for user tokens."""
    display_name: str | None = None
    """User's display name. Only present for user tokens."""
    expires_in: int
    """Number of seconds until the access token expires."""
    is_comply: bool | None = None
    """Whether the user has complied with required legal agreements."""
    jflgs: int | None = None
    """JWT flags bitmask encoding supplemental token properties."""
    namespace: str
    """Namespace of the token."""
    namespace_roles: list[AccountcommonNamespaceRole] | None = None
    """List of namespace-scoped roles assigned to the user. Only present for user tokens."""
    permissions: list[AccountcommonPermission]
    """List of explicit permissions granted to the user."""
    platform_id: str | None = None
    """Third-party platform identifier for the linked platform account."""
    platform_user_id: str | None = None
    """User identifier on the third-party platform."""
    refresh_expires_in: int | None = None
    """Number of seconds until the refresh token expires. Only present for user tokens."""
    refresh_token: str | None = None
    """JWT refresh token for obtaining a new access token. Only present for user tokens."""
    roles: list[str] | None = None
    """List of IAM role IDs assigned to the user. Deprecated; use namespace_roles instead."""
    scope: str
    """Space-separated list of OAuth scopes granted to the token."""
    simultaneous_platform_id: str | None = None
    """Third-party platform identifier for a simultaneously logged-in platform account."""
    simultaneous_platform_user_id: str | None = None
    """User identifier on the simultaneously logged-in third-party platform."""
    token_type: str
    """Token type. Valid values: Bearer."""
    unique_display_name: str | None = None
    """User's unique display name."""
    user_id: str | None = None
    """Unique identifier for the user. Only present for user tokens."""
    xuid: str | None = None
    """Xbox user identifier (XUID) for linked Xbox accounts."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelTokenWithDeviceCookieResponse":
        return cls(
            access_token=d.get("access_token"),
            auth_trust_id=d.get("auth_trust_id"),
            bans=[AccountcommonJWTBan.from_dict(x) for x in d.get("bans") or []],
            display_name=d.get("display_name"),
            expires_in=d.get("expires_in"),
            is_comply=d.get("is_comply"),
            jflgs=d.get("jflgs"),
            namespace=d.get("namespace"),
            namespace_roles=[
                AccountcommonNamespaceRole.from_dict(x)
                for x in d.get("namespace_roles") or []
            ],
            permissions=[
                AccountcommonPermission.from_dict(x) for x in d.get("permissions") or []
            ],
            platform_id=d.get("platform_id"),
            platform_user_id=d.get("platform_user_id"),
            refresh_expires_in=d.get("refresh_expires_in"),
            refresh_token=d.get("refresh_token"),
            roles=d.get("roles", []),
            scope=d.get("scope"),
            simultaneous_platform_id=d.get("simultaneous_platform_id"),
            simultaneous_platform_user_id=d.get("simultaneous_platform_user_id"),
            token_type=d.get("token_type"),
            unique_display_name=d.get("unique_display_name"),
            user_id=d.get("user_id"),
            xuid=d.get("xuid"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.access_token is not None:
            out["access_token"] = self.access_token
        if self.auth_trust_id is not None:
            out["auth_trust_id"] = self.auth_trust_id
        if self.bans is not None:
            out["bans"] = [x.to_dict() for x in self.bans]
        if self.display_name is not None:
            out["display_name"] = self.display_name
        if self.expires_in is not None:
            out["expires_in"] = self.expires_in
        if self.is_comply is not None:
            out["is_comply"] = self.is_comply
        if self.jflgs is not None:
            out["jflgs"] = self.jflgs
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.namespace_roles is not None:
            out["namespace_roles"] = [x.to_dict() for x in self.namespace_roles]
        if self.permissions is not None:
            out["permissions"] = [x.to_dict() for x in self.permissions]
        if self.platform_id is not None:
            out["platform_id"] = self.platform_id
        if self.platform_user_id is not None:
            out["platform_user_id"] = self.platform_user_id
        if self.refresh_expires_in is not None:
            out["refresh_expires_in"] = self.refresh_expires_in
        if self.refresh_token is not None:
            out["refresh_token"] = self.refresh_token
        if self.roles is not None:
            out["roles"] = self.roles
        if self.scope is not None:
            out["scope"] = self.scope
        if self.simultaneous_platform_id is not None:
            out["simultaneous_platform_id"] = self.simultaneous_platform_id
        if self.simultaneous_platform_user_id is not None:
            out["simultaneous_platform_user_id"] = self.simultaneous_platform_user_id
        if self.token_type is not None:
            out["token_type"] = self.token_type
        if self.unique_display_name is not None:
            out["unique_display_name"] = self.unique_display_name
        if self.user_id is not None:
            out["user_id"] = self.user_id
        if self.xuid is not None:
            out["xuid"] = self.xuid
        return out
