# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsRequestReconcileMaxActiveSession:
    """Request to reconcile the active session count for a user."""

    user_id: str
    """AccelByte user ID to reconcile active session limits for."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsRequestReconcileMaxActiveSession":
        return cls(
            user_id=d.get("userID"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.user_id is not None:
            out["userID"] = self.user_id
        return out
