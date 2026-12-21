# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelConsentDetailsResponse:
    client_host: str
    client_id: str
    client_name: str
    redirect_uri: str
    redirect_uri_host: str
    redirect_uri_is_loopback: bool
    registration_type: str
    request_id: str
    requested_scopes: list[str]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelConsentDetailsResponse":
        return cls(
            client_host=d.get("clientHost"),
            client_id=d.get("clientId"),
            client_name=d.get("clientName"),
            redirect_uri=d.get("redirectUri"),
            redirect_uri_host=d.get("redirectUriHost"),
            redirect_uri_is_loopback=d.get("redirectUriIsLoopback"),
            registration_type=d.get("registrationType"),
            request_id=d.get("requestId"),
            requested_scopes=d.get("requestedScopes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_host is not None:
            out["clientHost"] = self.client_host
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_name is not None:
            out["clientName"] = self.client_name
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        if self.redirect_uri_host is not None:
            out["redirectUriHost"] = self.redirect_uri_host
        if self.redirect_uri_is_loopback is not None:
            out["redirectUriIsLoopback"] = self.redirect_uri_is_loopback
        if self.registration_type is not None:
            out["registrationType"] = self.registration_type
        if self.request_id is not None:
            out["requestId"] = self.request_id
        if self.requested_scopes is not None:
            out["requestedScopes"] = self.requested_scopes
        return out
