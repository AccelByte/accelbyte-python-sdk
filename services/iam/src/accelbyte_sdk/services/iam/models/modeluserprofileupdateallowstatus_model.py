# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelfieldupdateallowstatus_model import ModelFieldUpdateAllowStatus


@dataclass(kw_only=True)
class ModelUserProfileUpdateAllowStatus:
    """Update-allow status for each field in the user profile."""

    status: list[ModelFieldUpdateAllowStatus]
    """List of per-field update-allow status entries."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUserProfileUpdateAllowStatus":
        return cls(
            status=[
                ModelFieldUpdateAllowStatus.from_dict(x) for x in d.get("status") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.status is not None:
            out["status"] = [x.to_dict() for x in self.status]
        return out
