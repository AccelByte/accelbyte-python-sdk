# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelClientRegisterResponse:
    application_type: str | None = None
    client_id: str
    client_id_issued_at: int
    client_name: str
    client_uri: str | None = None
    grant_types: list[str] | None = None
    namespace: str
    redirect_uris: list[str]
    response_types: list[str] | None = None
    scopes: list[str] | None = None
    token_endpoint_auth_method: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelClientRegisterResponse":
        return cls(
            application_type=d.get("application_type"),
            client_id=d.get("client_id"),
            client_id_issued_at=d.get("client_id_issued_at"),
            client_name=d.get("client_name"),
            client_uri=d.get("client_uri"),
            grant_types=d.get("grant_types", []),
            namespace=d.get("namespace"),
            redirect_uris=d.get("redirect_uris", []),
            response_types=d.get("response_types", []),
            scopes=d.get("scopes", []),
            token_endpoint_auth_method=d.get("token_endpoint_auth_method"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.application_type is not None:
            out["application_type"] = self.application_type
        if self.client_id is not None:
            out["client_id"] = self.client_id
        if self.client_id_issued_at is not None:
            out["client_id_issued_at"] = self.client_id_issued_at
        if self.client_name is not None:
            out["client_name"] = self.client_name
        if self.client_uri is not None:
            out["client_uri"] = self.client_uri
        if self.grant_types is not None:
            out["grant_types"] = self.grant_types
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.redirect_uris is not None:
            out["redirect_uris"] = self.redirect_uris
        if self.response_types is not None:
            out["response_types"] = self.response_types
        if self.scopes is not None:
            out["scopes"] = self.scopes
        if self.token_endpoint_auth_method is not None:
            out["token_endpoint_auth_method"] = self.token_endpoint_auth_method
        return out
