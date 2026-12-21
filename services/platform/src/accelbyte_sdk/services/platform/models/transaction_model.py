# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .additionaldata_model import AdditionalData
from .currencysummary_model import CurrencySummary
from .paymentdata_model import PaymentData


@dataclass(kw_only=True)
class Transaction:
    """Payment transaction record including provider details, fees, and status."""

    additional_data: AdditionalData | None = None
    amount: int | None = None
    """Transaction amount."""
    currency: CurrencySummary | None = None
    ext_message: str | None = None
    """Message from the external payment provider."""
    ext_status_code: str | None = None
    """Status code returned by the external payment provider."""
    ext_tx_id: str | None = None
    """External transaction ID from the payment provider."""
    merchant_id: str | None = None
    """Unique identifier for the merchant."""
    notified: bool | None = None
    """Whether the service has sent the notification for this transaction."""
    payment_data: PaymentData | None = None
    payment_method: str | None = None
    """Payment method used for the transaction."""
    payment_method_fee: int | None = None
    """Fee charged by the payment method."""
    payment_provider_fee: int | None = None
    """Fee charged by the payment provider."""
    provider: str | None = None
    """Payment provider that processed the transaction."""
    sales_tax: int | None = None
    """Sales tax applied to the transaction."""
    status: str | None = None
    """Status of the transaction. Valid values: FAILED, FINISHED."""
    tax: int | None = None
    """Tax amount applied to the transaction."""
    tx_end_time: str | None = None
    """Timestamp when the transaction completed. Format: ISO 8601."""
    tx_id: str | None = None
    """Unique identifier for the transaction."""
    type_: str | None = None
    """Type of transaction. Valid values: AUTHORISATION, CHARGE, CHARGEBACK, CHARGEBACK_REVERSED, CHARGE_FAILED."""
    vat: int | None = None
    """VAT amount applied to the transaction."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Transaction":
        return cls(
            additional_data=AdditionalData.from_dict(d["additionalData"])
            if d.get("additionalData")
            else None,
            amount=d.get("amount"),
            currency=CurrencySummary.from_dict(d["currency"])
            if d.get("currency")
            else None,
            ext_message=d.get("extMessage"),
            ext_status_code=d.get("extStatusCode"),
            ext_tx_id=d.get("extTxId"),
            merchant_id=d.get("merchantId"),
            notified=d.get("notified"),
            payment_data=PaymentData.from_dict(d["paymentData"])
            if d.get("paymentData")
            else None,
            payment_method=d.get("paymentMethod"),
            payment_method_fee=d.get("paymentMethodFee"),
            payment_provider_fee=d.get("paymentProviderFee"),
            provider=d.get("provider"),
            sales_tax=d.get("salesTax"),
            status=d.get("status"),
            tax=d.get("tax"),
            tx_end_time=d.get("txEndTime"),
            tx_id=d.get("txId"),
            type_=d.get("type"),
            vat=d.get("vat"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_data is not None:
            out["additionalData"] = self.additional_data.to_dict()
        if self.amount is not None:
            out["amount"] = self.amount
        if self.currency is not None:
            out["currency"] = self.currency.to_dict()
        if self.ext_message is not None:
            out["extMessage"] = self.ext_message
        if self.ext_status_code is not None:
            out["extStatusCode"] = self.ext_status_code
        if self.ext_tx_id is not None:
            out["extTxId"] = self.ext_tx_id
        if self.merchant_id is not None:
            out["merchantId"] = self.merchant_id
        if self.notified is not None:
            out["notified"] = self.notified
        if self.payment_data is not None:
            out["paymentData"] = self.payment_data.to_dict()
        if self.payment_method is not None:
            out["paymentMethod"] = self.payment_method
        if self.payment_method_fee is not None:
            out["paymentMethodFee"] = self.payment_method_fee
        if self.payment_provider_fee is not None:
            out["paymentProviderFee"] = self.payment_provider_fee
        if self.provider is not None:
            out["provider"] = self.provider
        if self.sales_tax is not None:
            out["salesTax"] = self.sales_tax
        if self.status is not None:
            out["status"] = self.status
        if self.tax is not None:
            out["tax"] = self.tax
        if self.tx_end_time is not None:
            out["txEndTime"] = self.tx_end_time
        if self.tx_id is not None:
            out["txId"] = self.tx_id
        if self.type_ is not None:
            out["type"] = self.type_
        if self.vat is not None:
            out["vat"] = self.vat
        return out
