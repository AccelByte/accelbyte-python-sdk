# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentProviderConfigEdit:
    """A DTO object for creating/updating payment provider config"""

    aggregate: str | None = None
    """Aggregate payment provider. Accepts an empty value."""
    namespace: str
    """Namespace, * indicates all namespace"""
    region: str
    """Region, * indicates all regions"""
    sandbox_tax_jar_api_token: str | None = None
    """Sandbox taxjar api token"""
    specials: list[str] | None = None
    """Special payment providers = ['ALIPAY', 'WXPAY'], allow empty value"""
    tax_jar_api_token: str | None = None
    """Taxjar api token, required when taxJarEnabled=true and useGlobalTaxJarApiToken=false"""
    tax_jar_enabled: bool | None = None
    """Taxjar api integration enable"""
    use_global_tax_jar_api_token: bool | None = None
    """Only works when taxJarEnabled=true, and if useGlobalTaxJarApiToken is true, we will reset the taxJarApiToken as null"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentProviderConfigEdit":
        return cls(
            aggregate=d.get("aggregate"),
            namespace=d.get("namespace"),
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
        if self.namespace is not None:
            out["namespace"] = self.namespace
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
