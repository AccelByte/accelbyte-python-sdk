# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class AdyenConfig:
    """A DTO object for updating adyen config."""

    allowed_payment_methods: list[str] | None = None
    """Payment methods allowed to appear in the Adyen payment widget."""
    api_key: str | None = None
    """Api key, max length is 4096"""
    authorise_as_capture: bool | None = None
    """Authorise as capture means no separated capture event"""
    blocked_payment_methods: list[str] | None = None
    """Payment methods blocked from appearing in the Adyen payment widget."""
    client_key: str | None = None
    """Client key, max length is 4096"""
    drop_in_settings: str | None = None
    """Adyen drop in settings json string"""
    live_endpoint_url_prefix: str | None = None
    """Provide the unique live url prefix from the 'API URLs and Response' menu in the Adyen Customer Area. Under sandbox env, please input random words."""
    merchant_account: str | None = None
    """Merchant account, max length is 255"""
    notification_hmac_key: str | None = None
    """Notification hmac key, max length is 4096"""
    notification_password: str | None = None
    """Notification password, max length is 255"""
    notification_username: str | None = None
    """Notification username, max length is 255"""
    return_url: str | None = None
    """Return url, max length is 2000"""
    settings: str | None = None
    """Adyen settings json string(Deprecated, please use dropInSettings field) adyen settings docs: https://docs.adyen.com/checkout/web-sdk/customization/settings/"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "AdyenConfig":
        return cls(
            allowed_payment_methods=d.get("allowedPaymentMethods", []),
            api_key=d.get("apiKey"),
            authorise_as_capture=d.get("authoriseAsCapture"),
            blocked_payment_methods=d.get("blockedPaymentMethods", []),
            client_key=d.get("clientKey"),
            drop_in_settings=d.get("dropInSettings"),
            live_endpoint_url_prefix=d.get("liveEndpointUrlPrefix"),
            merchant_account=d.get("merchantAccount"),
            notification_hmac_key=d.get("notificationHmacKey"),
            notification_password=d.get("notificationPassword"),
            notification_username=d.get("notificationUsername"),
            return_url=d.get("returnUrl"),
            settings=d.get("settings"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allowed_payment_methods is not None:
            out["allowedPaymentMethods"] = self.allowed_payment_methods
        if self.api_key is not None:
            out["apiKey"] = self.api_key
        if self.authorise_as_capture is not None:
            out["authoriseAsCapture"] = self.authorise_as_capture
        if self.blocked_payment_methods is not None:
            out["blockedPaymentMethods"] = self.blocked_payment_methods
        if self.client_key is not None:
            out["clientKey"] = self.client_key
        if self.drop_in_settings is not None:
            out["dropInSettings"] = self.drop_in_settings
        if self.live_endpoint_url_prefix is not None:
            out["liveEndpointUrlPrefix"] = self.live_endpoint_url_prefix
        if self.merchant_account is not None:
            out["merchantAccount"] = self.merchant_account
        if self.notification_hmac_key is not None:
            out["notificationHmacKey"] = self.notification_hmac_key
        if self.notification_password is not None:
            out["notificationPassword"] = self.notification_password
        if self.notification_username is not None:
            out["notificationUsername"] = self.notification_username
        if self.return_url is not None:
            out["returnUrl"] = self.return_url
        if self.settings is not None:
            out["settings"] = self.settings
        return out
