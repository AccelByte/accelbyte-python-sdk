# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelserrordetails_model import ModelsErrorDetails


@dataclass(kw_only=True)
class ModelsBulkUnlockAchievementResponse:
    """Result for an individual achievement in a bulk unlock request."""

    achievement_code: str
    """Unique code for the achievement."""
    error_detail: ModelsErrorDetails | None = None
    success: bool
    """Whether the achievement unlock succeeded."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsBulkUnlockAchievementResponse":
        return cls(
            achievement_code=d.get("achievementCode"),
            error_detail=ModelsErrorDetails.from_dict(d["errorDetail"])
            if d.get("errorDetail")
            else None,
            success=d.get("success"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.achievement_code is not None:
            out["achievementCode"] = self.achievement_code
        if self.error_detail is not None:
            out["errorDetail"] = self.error_detail.to_dict()
        if self.success is not None:
            out["success"] = self.success
        return out
