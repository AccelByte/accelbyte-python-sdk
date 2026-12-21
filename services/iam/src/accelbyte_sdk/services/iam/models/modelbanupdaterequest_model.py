# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelBanUpdateRequest:
    """Request to enable or disable an existing ban."""

    enabled: bool
    """Whether the ban is active."""
    skip_notif: bool
    """Whether to suppress the status change notification to the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBanUpdateRequest":
        return cls(
            enabled=d.get("enabled"),
            skip_notif=d.get("skipNotif"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.enabled is not None:
            out["enabled"] = self.enabled
        if self.skip_notif is not None:
            out["skipNotif"] = self.skip_notif
        return out
