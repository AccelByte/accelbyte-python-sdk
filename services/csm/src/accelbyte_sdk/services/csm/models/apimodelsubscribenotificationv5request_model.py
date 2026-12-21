# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelsubscriberitemv5request_model import ApimodelSubscriberItemV5Request


@dataclass(kw_only=True)
class ApimodelSubscribeNotificationV5Request:
    notification_type: str
    subscribers: list[ApimodelSubscriberItemV5Request]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSubscribeNotificationV5Request":
        return cls(
            notification_type=d.get("notificationType"),
            subscribers=[
                ApimodelSubscriberItemV5Request.from_dict(x)
                for x in d.get("subscribers") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        if self.subscribers is not None:
            out["subscribers"] = [x.to_dict() for x in self.subscribers]
        return out
