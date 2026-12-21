# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelSelfSubscribeNotificationV5Request:
    notification_type: str

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ApimodelSelfSubscribeNotificationV5Request":
        return cls(
            notification_type=d.get("notificationType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        return out
