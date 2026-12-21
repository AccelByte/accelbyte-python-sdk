# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelSSOPlatformCredentialResponse:
    """SSO platform integration credentials and configuration."""

    acs_url: str
    """Assertion Consumer Service URL that receives SAML responses."""
    app_id: str
    """Application ID registered with the SSO provider."""
    federation_metadata_url: str
    """URL of the identity provider federation metadata document."""
    is_active: bool
    """Whether this SSO integration is currently active."""
    namespace: str
    """Namespace the integration belongs to."""
    platform_id: str
    """Third-party platform identifier."""
    redirect_uri: str
    """URI to redirect the user to after SSO authentication."""
    secret: str
    """Client secret for authenticating with the SSO provider."""
    sso_url: str
    """SSO sign-on URL for initiating authentication."""
    truncated_api_key: str
    """First few characters of key"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSSOPlatformCredentialResponse":
        return cls(
            acs_url=d.get("acsUrl"),
            app_id=d.get("appId"),
            federation_metadata_url=d.get("federationMetadataUrl"),
            is_active=d.get("isActive"),
            namespace=d.get("namespace"),
            platform_id=d.get("platformId"),
            redirect_uri=d.get("redirectUri"),
            secret=d.get("secret"),
            sso_url=d.get("ssoUrl"),
            truncated_api_key=d.get("truncatedApiKey"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acs_url is not None:
            out["acsUrl"] = self.acs_url
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.federation_metadata_url is not None:
            out["federationMetadataUrl"] = self.federation_metadata_url
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.platform_id is not None:
            out["platformId"] = self.platform_id
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.secret is not None:
            out["secret"] = self.secret
        if self.sso_url is not None:
            out["ssoUrl"] = self.sso_url
        if self.truncated_api_key is not None:
            out["truncatedApiKey"] = self.truncated_api_key
        return out
