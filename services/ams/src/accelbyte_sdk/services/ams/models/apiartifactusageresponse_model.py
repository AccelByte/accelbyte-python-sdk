# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIArtifactUsageResponse:
    """Artifact storage usage and quota information for a namespace."""

    quota_bytes: int
    """Total artifact storage quota for the namespace, in bytes."""
    remaining_bytes: int
    """Remaining artifact storage available for the namespace, in bytes."""
    used_bytes: int
    """Artifact storage currently used by the namespace, in bytes."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIArtifactUsageResponse":
        return cls(
            quota_bytes=d.get("quotaBytes"),
            remaining_bytes=d.get("remainingBytes"),
            used_bytes=d.get("usedBytes"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.quota_bytes is not None:
            out["quotaBytes"] = self.quota_bytes
        if self.remaining_bytes is not None:
            out["remainingBytes"] = self.remaining_bytes
        if self.used_bytes is not None:
            out["usedBytes"] = self.used_bytes
        return out
