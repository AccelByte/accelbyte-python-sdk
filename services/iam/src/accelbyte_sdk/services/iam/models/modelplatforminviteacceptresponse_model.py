# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelPlatformInviteAcceptResponse:
    redirect_uri: str
    """Redirect URI of the client that carries the authorization code and state."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelPlatformInviteAcceptResponse":
        return cls(
            redirect_uri=d.get("redirectUri"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.redirect_uri is not None:
            out["redirectUri"] = self.redirect_uri
        return out
