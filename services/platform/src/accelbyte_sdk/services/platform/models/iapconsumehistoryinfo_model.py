# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .clientrequestparameter_model import ClientRequestParameter
from .consumeitem_model import ConsumeItem
from .requesthistory_model import RequestHistory


@dataclass(kw_only=True)
class IAPConsumeHistoryInfo:
    """History record of an IAP consumption request, including status and request details."""

    client_request_parameter: ClientRequestParameter | None = None
    consume_items: list[ConsumeItem] | None = None
    """Items consumed in this IAP request."""
    iap_type: str | None = None
    """IAP platform type. Valid values: APPLE, EPICGAMES, GOOGLE, OCULUS, PLAYSTATION, STADIA, STEAM, TWITCH, XBOX."""
    id_: str | None = None
    """Unique identifier for the consume history record."""
    namespace: str | None = None
    """Game namespace"""
    request_body: dict[str, Any] | None = None
    """Raw data sent to the IAP provider."""
    request_histories: list[RequestHistory] | None = None
    """History of previous request attempts for this consume operation."""
    request_url: str | None = None
    """URL of the IAP provider consume operation."""
    status: str | None = None
    """Status of the consume request. Valid values: FAIL, PENDING, SUCCESS."""
    user_id: str | None = None
    """AccelByte user ID"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IAPConsumeHistoryInfo":
        return cls(
            client_request_parameter=ClientRequestParameter.from_dict(
                d["clientRequestParameter"]
            )
            if d.get("clientRequestParameter")
            else None,
            consume_items=[
                ConsumeItem.from_dict(x) for x in d.get("consumeItems") or []
            ],
            iap_type=d.get("iapType"),
            id_=d.get("id"),
            namespace=d.get("namespace"),
            request_body=d.get("requestBody"),
            request_histories=[
                RequestHistory.from_dict(x) for x in d.get("requestHistories") or []
            ],
            request_url=d.get("requestUrl"),
            status=d.get("status"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.client_request_parameter is not None:
            out["clientRequestParameter"] = self.client_request_parameter.to_dict()
        if self.consume_items is not None:
            out["consumeItems"] = [x.to_dict() for x in self.consume_items]
        if self.iap_type is not None:
            out["iapType"] = self.iap_type
        if self.id_ is not None:
            out["id"] = self.id_
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.request_body is not None:
            out["requestBody"] = self.request_body
        if self.request_histories is not None:
            out["requestHistories"] = [x.to_dict() for x in self.request_histories]
        if self.request_url is not None:
            out["requestUrl"] = self.request_url
        if self.status is not None:
            out["status"] = self.status
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
