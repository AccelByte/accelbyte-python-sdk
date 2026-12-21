# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsRequestDeleteResponse:
    """Confirmation of a submitted account deletion request, identifying the affected user and namespace."""

    namespace: str
    """Namespace the deletion request belongs to."""
    user_id: str
    """AccelByte user ID of the account scheduled for deletion."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRequestDeleteResponse":
        return cls(
            namespace=d.get("Namespace"),
            user_id=d.get("UserID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.namespace is not None:
            out["Namespace"] = self.namespace
        if self.user_id is not None:
            out["UserID"] = self.user_id
        return out
