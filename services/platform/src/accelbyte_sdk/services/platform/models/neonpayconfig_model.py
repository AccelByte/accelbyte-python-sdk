# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NeonPayConfig:
    """A DTO object for updating Neon Pay config."""

    api_key: str | None = None
    """NeonPay API key used to authenticate payment requests."""
    webhook_secret_key: str | None = None
    """Secret key used to verify the authenticity of NeonPay webhook events."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NeonPayConfig":
        return cls(
            api_key=d.get("apiKey"),
            webhook_secret_key=d.get("webhookSecretKey"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.api_key is not None:
            out["apiKey"] = self.api_key
        if self.webhook_secret_key is not None:
            out["webhookSecretKey"] = self.webhook_secret_key
        return out
