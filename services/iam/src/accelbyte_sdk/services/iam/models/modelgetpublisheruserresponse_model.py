# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelGetPublisherUserResponse:
    """Publisher namespace user mapping."""

    namespace: str
    """Publisher namespace."""
    user_id: str
    """AccelByte user ID in the publisher namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetPublisherUserResponse":
        return cls(
            namespace=d.get("Namespace"),
            user_id=d.get("UserId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.user_id is not None:
            out["UserId"] = self.user_id
        return out
