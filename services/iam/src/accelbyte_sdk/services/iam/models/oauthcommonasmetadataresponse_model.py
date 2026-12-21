# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthcommonASMetadataResponse:
    authorization_endpoint: str
    authorization_response_iss_parameter_supported: bool | None = None
    client_id_metadata_document_supported: bool | None = None
    code_challenge_methods_supported: list[str]
    grant_types_supported: list[str]
    issuer: str
    jwks_uri: str
    registration_endpoint: str | None = None
    response_types_supported: list[str]
    scopes_supported: list[str]
    token_endpoint: str
    token_endpoint_auth_methods_supported: list[str]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthcommonASMetadataResponse":
        return cls(
            authorization_endpoint=d.get("authorization_endpoint"),
            authorization_response_iss_parameter_supported=d.get(
                "authorization_response_iss_parameter_supported"
            ),
            client_id_metadata_document_supported=d.get(
                "client_id_metadata_document_supported"
            ),
            code_challenge_methods_supported=d.get(
                "code_challenge_methods_supported", []
            ),
            grant_types_supported=d.get("grant_types_supported", []),
            issuer=d.get("issuer"),
            jwks_uri=d.get("jwks_uri"),
            registration_endpoint=d.get("registration_endpoint"),
            response_types_supported=d.get("response_types_supported", []),
            scopes_supported=d.get("scopes_supported", []),
            token_endpoint=d.get("token_endpoint"),
            token_endpoint_auth_methods_supported=d.get(
                "token_endpoint_auth_methods_supported", []
            ),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.authorization_endpoint is not None:
            out["authorization_endpoint"] = self.authorization_endpoint
        if self.authorization_response_iss_parameter_supported is not None:
            out[
                "authorization_response_iss_parameter_supported"
            ] = self.authorization_response_iss_parameter_supported
        if self.client_id_metadata_document_supported is not None:
            out[
                "client_id_metadata_document_supported"
            ] = self.client_id_metadata_document_supported
        if self.code_challenge_methods_supported is not None:
            out[
                "code_challenge_methods_supported"
            ] = self.code_challenge_methods_supported
        if self.grant_types_supported is not None:
            out["grant_types_supported"] = self.grant_types_supported
        if self.issuer is not None:
            out["issuer"] = self.issuer
        if self.jwks_uri is not None:
            out["jwks_uri"] = self.jwks_uri
        if self.registration_endpoint is not None:
            out["registration_endpoint"] = self.registration_endpoint
        if self.response_types_supported is not None:
            out["response_types_supported"] = self.response_types_supported
        if self.scopes_supported is not None:
            out["scopes_supported"] = self.scopes_supported
        if self.token_endpoint is not None:
            out["token_endpoint"] = self.token_endpoint
        if self.token_endpoint_auth_methods_supported is not None:
            out[
                "token_endpoint_auth_methods_supported"
            ] = self.token_endpoint_auth_methods_supported
        return out
