# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsTTLConfigDTO:
    """Time-to-live configuration controlling record expiry behavior."""

    action: str
    """Action taken when the record expires. Valid values: DELETE."""
    expires_at: str
    """Timestamp when the record expires. Format: RFC 3339 (ISO 8601)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsTTLConfigDTO":
        return cls(
            action=d.get("action"),
            expires_at=d.get("expires_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.expires_at is not None:
            out["expires_at"] = self.expires_at
        return out
