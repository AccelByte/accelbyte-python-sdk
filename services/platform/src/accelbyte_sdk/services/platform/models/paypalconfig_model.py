# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PayPalConfig:
    """A DTO object for updating PayPal config."""

    client_id: str | None = None
    """PayPal OAuth client ID."""
    client_secret: str | None = None
    """Client secret, max length is 4096"""
    return_url: str | None = None
    """Return url, max length is 2048"""
    web_hook_id: str | None = None
    """PayPal webhook ID for receiving payment event notifications."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PayPalConfig":
        return cls(
            client_id=d.get("clientID"),
            client_secret=d.get("clientSecret"),
            return_url=d.get("returnUrl"),
            web_hook_id=d.get("webHookId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_id is not None:
            out["clientID"] = self.client_id
        if self.client_secret is not None:
            out["clientSecret"] = self.client_secret
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.web_hook_id is not None:
            out["webHookId"] = self.web_hook_id
        return out
