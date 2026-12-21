# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ApimodelSubscriberItemV5Request:
    email_address: str | None = None
    user_id: str | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelSubscriberItemV5Request":
        return cls(
            email_address=d.get("emailAddress"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.email_address is not None:
            out["emailAddress"] = self.email_address
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
