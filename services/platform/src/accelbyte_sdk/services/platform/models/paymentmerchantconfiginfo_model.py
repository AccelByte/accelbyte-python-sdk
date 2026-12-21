# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .adyenconfig_model import AdyenConfig
from .alipayconfig_model import AliPayConfig
from .checkoutconfig_model import CheckoutConfig
from .neonpayconfig_model import NeonPayConfig
from .paypalconfig_model import PayPalConfig
from .stripeconfig_model import StripeConfig
from .wxpayconfiginfo_model import WxPayConfigInfo
from .xsollaconfig_model import XsollaConfig
from .xsollapaywallconfig_model import XsollaPaywallConfig


@dataclass(kw_only=True)
class PaymentMerchantConfigInfo:
    """Merchant payment configuration containing provider-specific credentials for live and sandbox environments."""

    adyen_config: AdyenConfig | None = None
    """Adyen live environment configuration."""
    adyen_sandbox_config: AdyenConfig | None = None
    """Adyen sandbox environment configuration."""
    ali_pay_config: AliPayConfig | None = None
    """Alipay live environment configuration."""
    ali_pay_sandbox_config: AliPayConfig | None = None
    """Alipay sandbox environment configuration."""
    checkout_config: CheckoutConfig | None = None
    """Checkout.com live environment configuration."""
    checkout_sandbox_config: CheckoutConfig | None = None
    """Checkout.com sandbox environment configuration."""
    created_at: str
    """Timestamp when the configuration was created. Format: ISO 8601 (RFC 3339)."""
    id_: str
    """Unique identifier for this merchant configuration."""
    neon_pay_config: NeonPayConfig | None = None
    """NeonPay live environment configuration."""
    neon_pay_sandbox_config: NeonPayConfig | None = None
    """NeonPay sandbox environment configuration."""
    pay_pal_config: PayPalConfig | None = None
    """PayPal live environment configuration."""
    pay_pal_sandbox_config: PayPalConfig | None = None
    """PayPal sandbox environment configuration."""
    stripe_config: StripeConfig | None = None
    """Stripe live environment configuration."""
    stripe_sandbox_config: StripeConfig | None = None
    """Stripe sandbox environment configuration."""
    updated_at: str
    """Timestamp when the configuration was last updated. Format: ISO 8601 (RFC 3339)."""
    wx_pay_config: WxPayConfigInfo | None = None
    """WeChat Pay live environment configuration."""
    xsolla_config: XsollaConfig | None = None
    """Xsolla live environment configuration."""
    xsolla_paywall_config: XsollaPaywallConfig | None = None
    """Xsolla paywall environment configuration."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentMerchantConfigInfo":
        return cls(
            adyen_config=AdyenConfig.from_dict(d["adyenConfig"])
            if d.get("adyenConfig")
            else None,
            adyen_sandbox_config=AdyenConfig.from_dict(d["adyenSandboxConfig"])
            if d.get("adyenSandboxConfig")
            else None,
            ali_pay_config=AliPayConfig.from_dict(d["aliPayConfig"])
            if d.get("aliPayConfig")
            else None,
            ali_pay_sandbox_config=AliPayConfig.from_dict(d["aliPaySandboxConfig"])
            if d.get("aliPaySandboxConfig")
            else None,
            checkout_config=CheckoutConfig.from_dict(d["checkoutConfig"])
            if d.get("checkoutConfig")
            else None,
            checkout_sandbox_config=CheckoutConfig.from_dict(d["checkoutSandboxConfig"])
            if d.get("checkoutSandboxConfig")
            else None,
            created_at=d.get("createdAt"),
            id_=d.get("id"),
            neon_pay_config=NeonPayConfig.from_dict(d["neonPayConfig"])
            if d.get("neonPayConfig")
            else None,
            neon_pay_sandbox_config=NeonPayConfig.from_dict(d["neonPaySandboxConfig"])
            if d.get("neonPaySandboxConfig")
            else None,
            pay_pal_config=PayPalConfig.from_dict(d["payPalConfig"])
            if d.get("payPalConfig")
            else None,
            pay_pal_sandbox_config=PayPalConfig.from_dict(d["payPalSandboxConfig"])
            if d.get("payPalSandboxConfig")
            else None,
            stripe_config=StripeConfig.from_dict(d["stripeConfig"])
            if d.get("stripeConfig")
            else None,
            stripe_sandbox_config=StripeConfig.from_dict(d["stripeSandboxConfig"])
            if d.get("stripeSandboxConfig")
            else None,
            updated_at=d.get("updatedAt"),
            wx_pay_config=WxPayConfigInfo.from_dict(d["wxPayConfig"])
            if d.get("wxPayConfig")
            else None,
            xsolla_config=XsollaConfig.from_dict(d["xsollaConfig"])
            if d.get("xsollaConfig")
            else None,
            xsolla_paywall_config=XsollaPaywallConfig.from_dict(
                d["xsollaPaywallConfig"]
            )
            if d.get("xsollaPaywallConfig")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.adyen_config is not None:
            out["adyenConfig"] = self.adyen_config.to_dict()
        if self.adyen_sandbox_config is not None:
            out["adyenSandboxConfig"] = self.adyen_sandbox_config.to_dict()
        if self.ali_pay_config is not None:
            out["aliPayConfig"] = self.ali_pay_config.to_dict()
        if self.ali_pay_sandbox_config is not None:
            out["aliPaySandboxConfig"] = self.ali_pay_sandbox_config.to_dict()
        if self.checkout_config is not None:
            out["checkoutConfig"] = self.checkout_config.to_dict()
        if self.checkout_sandbox_config is not None:
            out["checkoutSandboxConfig"] = self.checkout_sandbox_config.to_dict()
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.id_ is not None:
            out["id"] = self.id_
        if self.neon_pay_config is not None:
            out["neonPayConfig"] = self.neon_pay_config.to_dict()
        if self.neon_pay_sandbox_config is not None:
            out["neonPaySandboxConfig"] = self.neon_pay_sandbox_config.to_dict()
        if self.pay_pal_config is not None:
            out["payPalConfig"] = self.pay_pal_config.to_dict()
        if self.pay_pal_sandbox_config is not None:
            out["payPalSandboxConfig"] = self.pay_pal_sandbox_config.to_dict()
        if self.stripe_config is not None:
            out["stripeConfig"] = self.stripe_config.to_dict()
        if self.stripe_sandbox_config is not None:
            out["stripeSandboxConfig"] = self.stripe_sandbox_config.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.wx_pay_config is not None:
            out["wxPayConfig"] = self.wx_pay_config.to_dict()
        if self.xsolla_config is not None:
            out["xsollaConfig"] = self.xsolla_config.to_dict()
        if self.xsolla_paywall_config is not None:
            out["xsollaPaywallConfig"] = self.xsolla_paywall_config.to_dict()
        return out
