# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelBulkSubscribeV5Item:
    email_address: str | None = None
    notification_type: dict[str, bool]
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelBulkSubscribeV5Item":
        return cls(
            email_address=d.get("emailAddress"),
            notification_type=d.get("notificationType"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.notification_type is not None:
            out["notificationType"] = self.notification_type
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
