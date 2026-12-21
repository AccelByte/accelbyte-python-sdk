# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TwitchIAPConfigInfo:
    """Twitch IAP configuration for a namespace, including client and organization IDs."""

    client_id: str | None = None
    """Twitch client id"""
    client_secret: str | None = None
    """Twitch client secret"""
    namespace: str
    """Game namespace."""
    organization_id: str | None = None
    """Twitch organization Id"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TwitchIAPConfigInfo":
        return cls(
            client_id=d.get("clientId"),
            client_secret=d.get("clientSecret"),
            namespace=d.get("namespace"),
            organization_id=d.get("organizationId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientId"] = self.client_id
        if self.client_secret is not None:
            out["clientSecret"] = self.client_secret
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.organization_id is not None:
            out["organizationId"] = self.organization_id
        return out
