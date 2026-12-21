# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsubscriberitemv5response_model import ApimodelSubscriberItemV5Response


@dataclass(kw_only=True)
class ApimodelSubscribeNotificationV5Response:
    notification_type: str
    subscriptions: list[ApimodelSubscriberItemV5Response]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSubscribeNotificationV5Response":
        return cls(
            notification_type=d.get("notificationType"),
            subscriptions=[
                ApimodelSubscriberItemV5Response.from_dict(x)
                for x in d.get("subscriptions") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        if self.subscriptions is not None:
            out["subscriptions"] = [x.to_dict() for x in self.subscriptions]
        return out
