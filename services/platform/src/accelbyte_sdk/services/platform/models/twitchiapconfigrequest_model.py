# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TwitchIAPConfigRequest:
    """Configuration request for Twitch IAP integration."""

    client_id: str | None = None
    """Twitch client id"""
    client_secret: str | None = None
    """Twitch client secret"""
    organization_id: str | None = None
    """Twitch organization Id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TwitchIAPConfigRequest":
        return cls(
            client_id=d.get("clientId"),
            client_secret=d.get("clientSecret"),
            organization_id=d.get("organizationId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_secret is not None:
            out["clientSecret"] = self.client_secret
        if self.organization_id is not None:
            out["organizationId"] = self.organization_id
        return out
