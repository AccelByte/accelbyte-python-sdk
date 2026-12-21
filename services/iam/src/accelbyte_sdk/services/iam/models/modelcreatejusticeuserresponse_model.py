# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCreateJusticeUserResponse:
    """Response from creating a Justice user account."""

    namespace: str
    """Namespace of the newly created Justice user."""
    user_id: str
    """AccelByte user ID of the created Justice user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCreateJusticeUserResponse":
        return cls(
            namespace=d.get("namespace"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
