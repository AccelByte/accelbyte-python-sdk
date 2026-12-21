# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelSSOPlatformCredentialRequest:
    """Credentials and connection configuration for an SSO platform integration."""

    acs_url: str
    """Assertion Consumer Service URL that receives SAML responses."""
    api_key: str
    """API key for authenticating with the SSO provider."""
    app_id: str
    """Application ID registered with the SSO provider."""
    federation_metadata_url: str
    """URL of the identity provider federation metadata document."""
    is_active: bool | None = None
    """Whether this SSO integration is currently active."""
    redirect_uri: str
    """URI to redirect the user to after SSO authentication."""
    secret: str
    """Client secret for authenticating with the SSO provider."""
    sso_url: str
    """SSO sign-on URL for initiating authentication."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelSSOPlatformCredentialRequest":
        return cls(
            acs_url=d.get("acsUrl"),
            api_key=d.get("apiKey"),
            app_id=d.get("appId"),
            federation_metadata_url=d.get("federationMetadataUrl"),
            is_active=d.get("isActive"),
            redirect_uri=d.get("redirectUri"),
            secret=d.get("secret"),
            sso_url=d.get("ssoUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acs_url is not None:
            out["acsUrl"] = self.acs_url
        if self.api_key is not None:
            out["apiKey"] = self.api_key
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.federation_metadata_url is not None:
            out["federationMetadataUrl"] = self.federation_metadata_url
        if self.is_active is not None:
            out["isActive"] = self.is_active
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.secret is not None:
            out["secret"] = self.secret
        if self.sso_url is not None:
            out["ssoUrl"] = self.sso_url
        return out
