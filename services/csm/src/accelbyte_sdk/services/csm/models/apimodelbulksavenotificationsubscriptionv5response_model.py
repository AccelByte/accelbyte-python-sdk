# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelbulksavenotificationsubscriberv5item_model import (
    ApimodelBulkSaveNotificationSubscriberV5Item,
)


@dataclass(kw_only=True)
class ApimodelBulkSaveNotificationSubscriptionV5Response:
    max_subscriptions: int
    subscriptions: list[ApimodelBulkSaveNotificationSubscriberV5Item]

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelBulkSaveNotificationSubscriptionV5Response":
        return cls(
            max_subscriptions=d.get("maxSubscriptions"),
            subscriptions=[
                ApimodelBulkSaveNotificationSubscriberV5Item.from_dict(x)
                for x in d.get("subscriptions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.max_subscriptions is not None:
            out["maxSubscriptions"] = self.max_subscriptions
        if self.subscriptions is not None:
            out["subscriptions"] = [x.to_dict() for x in self.subscriptions]
        return out
