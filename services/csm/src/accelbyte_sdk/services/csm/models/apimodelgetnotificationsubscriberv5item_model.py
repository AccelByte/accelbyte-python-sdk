# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelnotificationtype_model import ApimodelNotificationType


@dataclass(kw_only=True)
class ApimodelGetNotificationSubscriberV5Item:
    display_name: str | None = None
    email_address: str | None = None
    notification_types: list[ApimodelNotificationType]
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelGetNotificationSubscriberV5Item":
        return cls(
            display_name=d.get("displayName"),
            email_address=d.get("emailAddress"),
            notification_types=[
                ApimodelNotificationType.from_dict(x)
                for x in d.get("notificationTypes") or []
            ],
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.display_name is not None:
            out["displayName"] = self.display_name
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.notification_types is not None:
            out["notificationTypes"] = [x.to_dict() for x in self.notification_types]
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
