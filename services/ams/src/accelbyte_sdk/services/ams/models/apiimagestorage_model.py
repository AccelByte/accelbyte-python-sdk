# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIImageStorage:
    """Image storage usage and quota information."""

    current_marked_for_deletion_bytes: int
    """Bytes currently used by images marked for deletion."""
    current_usage_bytes: int
    """Bytes currently used by stored images."""
    quota_bytes: int
    """Image storage quota in bytes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIImageStorage":
        return cls(
            current_marked_for_deletion_bytes=d.get("currentMarkedForDeletionBytes"),
            current_usage_bytes=d.get("currentUsageBytes"),
            quota_bytes=d.get("quotaBytes"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.current_marked_for_deletion_bytes is not None:
            out[
                "currentMarkedForDeletionBytes"
            ] = self.current_marked_for_deletion_bytes
        if self.current_usage_bytes is not None:
            out["currentUsageBytes"] = self.current_usage_bytes
        if self.quota_bytes is not None:
            out["quotaBytes"] = self.quota_bytes
        return out
