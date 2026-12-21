# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelUpdateRetentionSettingsRequest:
    cleanup_mode: str
    """What the retention cleanup job does in the namespace. Valid values: off (skip), report (count only), delete (delete expired rows)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelUpdateRetentionSettingsRequest":
        return cls(
            cleanup_mode=d.get("cleanupMode"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.cleanup_mode is not None:
            out["cleanupMode"] = self.cleanup_mode
        return out
