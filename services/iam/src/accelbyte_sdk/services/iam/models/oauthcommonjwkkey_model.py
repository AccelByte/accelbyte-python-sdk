# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OauthcommonJWKKey:
    """JSON Web Key (JWK) containing the public key parameters for token verification."""

    alg: str | None = None
    """Algorithm intended for use with the key (e.g., RS256)."""
    e: str | None = None
    """RSA public key exponent, base64url-encoded."""
    kid: str | None = None
    """Key ID used to identify this key."""
    kty: str
    """Key type (e.g., RSA)."""
    n: str | None = None
    """RSA public key modulus, base64url-encoded."""
    use: str | None = None
    """Intended use of the key. Valid values: sig (signature verification), enc (encryption)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthcommonJWKKey":
        return cls(
            alg=d.get("alg"),
            e=d.get("e"),
            kid=d.get("kid"),
            kty=d.get("kty"),
            n=d.get("n"),
            use=d.get("use"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.alg is not None:
            out["alg"] = self.alg
        if self.e is not None:
            out["e"] = self.e
        if self.kid is not None:
            out["kid"] = self.kid
        if self.kty is not None:
            out["kty"] = self.kty
        if self.n is not None:
            out["n"] = self.n
        if self.use is not None:
            out["use"] = self.use
        return out
