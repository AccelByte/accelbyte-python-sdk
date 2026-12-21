# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelGetNotificationSubscriberStatusV5Response:
    display_name: str | None = None
    email_address: str | None = None
    max_subscription: int
    notification_type: str
    subscribed: bool
    subscriptions_count: int
    user_id: str | None = None

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelGetNotificationSubscriberStatusV5Response":
        return cls(
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            max_subscription=d.get("maxSubscription"),
            notification_type=d.get("notificationType"),
            subscribed=d.get("subscribed"),
            subscriptions_count=d.get("subscriptionsCount"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.max_subscription is not None:
            out["maxSubscription"] = self.max_subscription
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        if self.subscribed is not None:
            out["subscribed"] = self.subscribed
        if self.subscriptions_count is not None:
            out["subscriptionsCount"] = self.subscriptions_count
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
