# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class StripeConfig:
    """A DTO object for updating stripe config."""

    allowed_payment_method_types: list[str] | None = None
    """Payment methods allowed when creating a payment intent."""
    publishable_key: str | None = None
    """Publishable key, max length is 4096"""
    secret_key: str | None = None
    """Secret key, max length is 4096"""
    webhook_secret: str | None = None
    """Webhook secret max length is 4096"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "StripeConfig":
        return cls(
            allowed_payment_method_types=d.get("allowedPaymentMethodTypes", []),
            publishable_key=d.get("publishableKey"),
            secret_key=d.get("secretKey"),
            webhook_secret=d.get("webhookSecret"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_payment_method_types is not None:
            out["allowedPaymentMethodTypes"] = self.allowed_payment_method_types
        if self.publishable_key is not None:
            out["publishableKey"] = self.publishable_key
        if self.secret_key is not None:
            out["secretKey"] = self.secret_key
        if self.webhook_secret is not None:
            out["webhookSecret"] = self.webhook_secret
        return out
