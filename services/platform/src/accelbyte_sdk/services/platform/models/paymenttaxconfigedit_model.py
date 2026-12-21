# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class PaymentTaxConfigEdit:
    """A DTO object for updating payment tax config"""

    sandbox_tax_jar_api_token: str | None = None
    """Sandbox taxJar API token"""
    tax_jar_api_token: str | None = None
    """TaxJar API token"""
    tax_jar_enabled: bool | None = None
    """Whether TaxJar integration is active."""
    tax_jar_product_codes_mapping: dict[str, str] | None = None
    """TaxJar product codes mappings, allow item types: APP, COINS, INGAMEITEM, BUNDLE, CODE, SUBSCRIPTION"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PaymentTaxConfigEdit":
        return cls(
            sandbox_tax_jar_api_token=d.get("sandboxTaxJarApiToken"),
            tax_jar_api_token=d.get("taxJarApiToken"),
            tax_jar_enabled=d.get("taxJarEnabled"),
            tax_jar_product_codes_mapping=d.get("taxJarProductCodesMapping"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.sandbox_tax_jar_api_token is not None:
            out["sandboxTaxJarApiToken"] = self.sandbox_tax_jar_api_token
        if self.tax_jar_api_token is not None:
            out["taxJarApiToken"] = self.tax_jar_api_token
        if self.tax_jar_enabled is not None:
            out["taxJarEnabled"] = self.tax_jar_enabled
        if self.tax_jar_product_codes_mapping is not None:
            out["taxJarProductCodesMapping"] = self.tax_jar_product_codes_mapping
        return out
