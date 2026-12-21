# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ConfigInfo:
    """Configuration entry details, including the key, value, namespace, and timestamps."""

    created_at: str | None = None
    """Creation timestamp for the configuration entry. Format: ISO 8601 (RFC 3339)."""
    key: str | None = None
    """Configuration key. Only alphanumeric characters allowed."""
    namespace: str | None = None
    """Namespace the configuration belongs to."""
    updated_at: str | None = None
    """Timestamp when the configuration entry was last updated. Format: ISO 8601."""
    value: str | None = None
    """Configuration value assigned to the key."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConfigInfo":
        return cls(
            created_at=d.get("createdAt"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.key is not None:
            out["key"] = self.key
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
