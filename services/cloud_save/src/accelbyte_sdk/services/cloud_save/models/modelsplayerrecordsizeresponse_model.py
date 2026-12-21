# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPlayerRecordSizeResponse:
    """Player record size information including current usage and remaining capacity."""

    current_size: int
    """Player record current size"""
    key: str
    """Player record identifier"""
    namespace: str
    """Namespace of the game"""
    remaining_size: int
    """Player record remaining size"""
    user_id: str
    """User ID who owns the record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPlayerRecordSizeResponse":
        return cls(
            current_size=d.get("current_size"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            remaining_size=d.get("remaining_size"),
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_size is not None:
            out["current_size"] = self.current_size
        if self.key is not None:
            out["key"] = self.key
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.remaining_size is not None:
            out["remaining_size"] = self.remaining_size
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out
