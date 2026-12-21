# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentProviderConfigInfo:
    """Payment provider configuration for a namespace and region."""

    aggregate: str | None = None
    """Aggregate payment provider. Accepts an empty value."""
    id_: str
    """Unique identifier for this provider configuration."""
    namespace: str
    """Game namespace."""
    payment_merchant_config_id: str | None = None
    """Unique identifier of the associated merchant configuration."""
    region: str
    """ISO country code for the region this configuration applies to."""
    sandbox_tax_jar_api_token: str | None = None
    """Sandbox taxjar api token"""
    specials: list[str] | None = None
    """Special payment providers = ['ALIPAY', 'WXPAY'], allow empty value"""
    tax_jar_api_token: str | None = None
    """Taxjar api token, required when taxJarEnabled=true and useGlobalTaxJarApiToken=false"""
    tax_jar_enabled: bool | None = None
    """Taxjar integration enabled"""
    use_global_tax_jar_api_token: bool | None = None
    """If use global taxjar token"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentProviderConfigInfo":
        return cls(
            aggregate=d.get("aggregate"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            payment_merchant_config_id=d.get("paymentMerchantConfigId"),
            region=d.get("region"),
            sandbox_tax_jar_api_token=d.get("sandboxTaxJarApiToken"),
            specials=d.get("specials", []),
            tax_jar_api_token=d.get("taxJarApiToken"),
            tax_jar_enabled=d.get("taxJarEnabled"),
            use_global_tax_jar_api_token=d.get("useGlobalTaxJarApiToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.aggregate is not None:
            out["aggregate"] = self.aggregate
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.payment_merchant_config_id is not None:
            out["paymentMerchantConfigId"] = self.payment_merchant_config_id
        if self.region is not None:
            out["region"] = self.region
        if self.sandbox_tax_jar_api_token is not None:
            out["sandboxTaxJarApiToken"] = self.sandbox_tax_jar_api_token
        if self.specials is not None:
            out["specials"] = self.specials
        if self.tax_jar_api_token is not None:
            out["taxJarApiToken"] = self.tax_jar_api_token
        if self.tax_jar_enabled is not None:
            out["taxJarEnabled"] = self.tax_jar_enabled
        if self.use_global_tax_jar_api_token is not None:
            out["useGlobalTaxJarApiToken"] = self.use_global_tax_jar_api_token
        return out
