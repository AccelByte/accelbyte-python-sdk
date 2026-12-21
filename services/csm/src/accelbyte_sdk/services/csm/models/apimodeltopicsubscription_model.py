# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelTopicSubscription:
    """App queue subscription to an async messaging topic."""

    app_id: str
    """Unique identifier of the extend app."""
    app_name: str
    """Name of the extend app."""
    queue_id: str
    """Unique identifier of the app queue."""
    subscription_arn: str
    """Amazon Resource Name (ARN) of the subscription."""
    subscription_id: str
    """Unique identifier of the subscription."""
    subscription_time: str
    """Timestamp when the subscription was created. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelTopicSubscription":
        return cls(
            app_id=d.get("appId"),
            app_name=d.get("appName"),
            queue_id=d.get("queueId"),
            subscription_arn=d.get("subscriptionArn"),
            subscription_id=d.get("subscriptionId"),
            subscription_time=d.get("subscriptionTime"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.queue_id is not None:
            out["queueId"] = self.queue_id
        if self.subscription_arn is not None:
            out["subscriptionArn"] = self.subscription_arn
        if self.subscription_id is not None:
            out["subscriptionId"] = self.subscription_id
        if self.subscription_time is not None:
            out["subscriptionTime"] = self.subscription_time
        return out
