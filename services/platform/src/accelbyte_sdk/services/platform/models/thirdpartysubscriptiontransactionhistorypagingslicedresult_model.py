# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .thirdpartysubscriptiontransactionhistoryinfo_model import (
    ThirdPartySubscriptionTransactionHistoryInfo,
)
from .paging_model import Paging


@dataclass(kw_only=True)
class ThirdPartySubscriptionTransactionHistoryPagingSlicedResult:
    """Paginated result containing third-party subscription transaction history records."""

    data: list[ThirdPartySubscriptionTransactionHistoryInfo]
    """List of transaction history records in the current page."""
    paging: Paging | None = None

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ThirdPartySubscriptionTransactionHistoryPagingSlicedResult":
        return cls(
            data=[
                ThirdPartySubscriptionTransactionHistoryInfo.from_dict(x)
                for x in d.get("data") or []
            ],
            paging=Paging.from_dict(d["paging"]) if d.get("paging") else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.data is not None:
            out["data"] = [x.to_dict() for x in self.data]
        if self.paging is not None:
            out["paging"] = self.paging.to_dict()
        return out
