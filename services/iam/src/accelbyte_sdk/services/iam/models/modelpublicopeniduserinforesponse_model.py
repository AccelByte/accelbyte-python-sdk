# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPublicOpenIDUserInfoResponse:
    """OpenID Connect UserInfo claims for the authenticated user."""

    email: str
    """Email address of the user."""
    email_verified: bool
    """Whether the user has verified their email address."""
    name: str
    """Full name of the user."""
    picture: str
    """URL of the user profile picture."""
    sub: str
    """Subject identifier uniquely identifying the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPublicOpenIDUserInfoResponse":
        return cls(
            email=d.get("email"),
            email_verified=d.get("email_verified"),
            name=d.get("name"),
            picture=d.get("picture"),
            sub=d.get("sub"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email is not None:
            out["email"] = self.email
        if self.email_verified is not None:
            out["email_verified"] = self.email_verified
        if self.name is not None:
            out["name"] = self.name
        if self.picture is not None:
            out["picture"] = self.picture
        if self.sub is not None:
            out["sub"] = self.sub
        return out
