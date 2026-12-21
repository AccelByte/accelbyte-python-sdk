# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .oauthcommonjwkkey_model import OauthcommonJWKKey


@dataclass(kw_only=True)
class OauthcommonJWKSet:
    """JSON Web Key Set (JWKS) containing the public keys used for token verification."""

    keys: list[OauthcommonJWKKey]
    """List of JSON Web Keys."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OauthcommonJWKSet":
        return cls(
            keys=[OauthcommonJWKKey.from_dict(x) for x in d.get("keys") or []],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.keys is not None:
            out["keys"] = [x.to_dict() for x in self.keys]
        return out
