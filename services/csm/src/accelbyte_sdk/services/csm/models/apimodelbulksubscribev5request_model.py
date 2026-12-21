# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimodelbulksubscribev5item_model import ApimodelBulkSubscribeV5Item


@dataclass(kw_only=True)
class ApimodelBulkSubscribeV5Request:
    subscribers: list[ApimodelBulkSubscribeV5Item]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelBulkSubscribeV5Request":
        return cls(
            subscribers=[
                ApimodelBulkSubscribeV5Item.from_dict(x)
                for x in d.get("subscribers") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.subscribers is not None:
            out["subscribers"] = [x.to_dict() for x in self.subscribers]
        return out
