# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelClientRegistrationRequest:
    application_type: str | None = None
    """OIDC application type: 'web' or 'native'. When omitted, redirect URIs are validated against the configured allowlist (legacy behavior; note this differs from OIDC's 'web' default). 'native' accepts loopback redirect URIs (e.g. http://127.0.0.1:{port}, http://localhost:{port}) without allowlisting per RFC 8252; 'web' rejects loopback redirect URIs."""
    client_name: str
    client_uri: str | None = None
    grant_types: list[str] | None = None
    """valid: authorization_code, refresh_token, default is:['authorization_code', 'refresh_token']"""
    redirect_uris: list[str]
    response_types: list[str] | None = None
    """valid: code, default is 'code'"""
    scopes: list[str] | None = None
    """valid value: [openid|email|offline_access|account|commerce|social|publishing|analytics]. offline_access is accepted for OIDC-style refresh token requests and requires no additional grant: refresh tokens are issued for authorization code grants regardless."""
    token_endpoint_auth_method: str | None = None
    """Currently, it only supports 'none', which is the default value. Any other valid values will always be substituted with 'none'."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelClientRegistrationRequest":
        return cls(
            application_type=d.get("application_type"),
            client_name=d.get("client_name"),
            client_uri=d.get("client_uri"),
            grant_types=d.get("grant_types", []),
            redirect_uris=d.get("redirect_uris", []),
            response_types=d.get("response_types", []),
            scopes=d.get("scopes", []),
            token_endpoint_auth_method=d.get("token_endpoint_auth_method"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.application_type is not None:
            out["application_type"] = self.application_type
        if self.client_name is not None:
            out["client_name"] = self.client_name
        if self.client_uri is not None:
            out["client_uri"] = self.client_uri
        if self.grant_types is not None:
            out["grant_types"] = self.grant_types
        if self.redirect_uris is not None:
            out["redirect_uris"] = self.redirect_uris
        if self.response_types is not None:
            out["response_types"] = self.response_types
        if self.scopes is not None:
            out["scopes"] = self.scopes
        if self.token_endpoint_auth_method is not None:
            out["token_endpoint_auth_method"] = self.token_endpoint_auth_method
        return out
