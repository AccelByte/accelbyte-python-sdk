# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelGetUserMappingV1:
    """User ID mapping across namespaces."""

    namespace: str
    """Target namespace for the user mapping."""
    user_id: str
    """AccelByte user ID in the target namespace."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelGetUserMappingV1":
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
