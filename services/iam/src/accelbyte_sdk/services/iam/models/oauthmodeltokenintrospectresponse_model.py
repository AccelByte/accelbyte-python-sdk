# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthmodelTokenIntrospectResponse:
    """Token introspection result containing claims about the token subject and validity."""

    active: bool
    """Whether the token is currently active and valid."""
    aud: str | None = None
    """Intended audience of the token."""
    client_id: str | None = None
    """OAuth client ID that issued the token."""
    exp: int | None = None
    """Unix timestamp when the token expires."""
    iat: int | None = None
    """Unix timestamp of token issuance."""
    scope: str | None = None
    """Space-separated list of OAuth scopes granted to the token."""
    sub: str | None = None
    """Subject identifier (user ID) for the token."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthmodelTokenIntrospectResponse":
        return cls(
            active=d.get("active"),
            aud=d.get("aud"),
            client_id=d.get("client_id"),
            exp=d.get("exp"),
            iat=d.get("iat"),
            scope=d.get("scope"),
            sub=d.get("sub"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.active is not None:
            out["active"] = self.active
        if self.aud is not None:
            out["aud"] = self.aud
        if self.client_id is not None:
            out["client_id"] = self.client_id
        if self.exp is not None:
            out["exp"] = self.exp
        if self.iat is not None:
            out["iat"] = self.iat
        if self.scope is not None:
            out["scope"] = self.scope
        if self.sub is not None:
            out["sub"] = self.sub
        return out
