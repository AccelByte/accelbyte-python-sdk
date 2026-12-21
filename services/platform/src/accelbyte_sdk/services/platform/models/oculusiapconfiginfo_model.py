# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class OculusIAPConfigInfo:
    """Oculus IAP configuration for a namespace, including the app ID and webhook verification token."""

    app_id: str | None = None
    """Oculus api app id"""
    app_secret: str | None = None
    """Oculus api app secret"""
    namespace: str
    """Game namespace."""
    webhook_verify_token: str | None = None
    """Oculus webhook verify token"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "OculusIAPConfigInfo":
        return cls(
            app_id=d.get("appId"),
            app_secret=d.get("appSecret"),
            namespace=d.get("namespace"),
            webhook_verify_token=d.get("webhookVerifyToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_secret is not None:
            out["appSecret"] = self.app_secret
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.webhook_verify_token is not None:
            out["webhookVerifyToken"] = self.webhook_verify_token
        return out
