# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class GlobalStatItemInfo:
    """Aggregated stat item value across all users in a namespace."""

    created_at: str
    """Timestamp when the system created the global stat item. Format: ISO 8601 (RFC 3339)."""
    global_aggregation_method: str | None = None
    """How individual user values combine into the global total."""
    namespace: str
    """Namespace the global stat item belongs to."""
    stat_code: str
    """The stat code this global item aggregates."""
    stat_name: str
    """Human-readable name of the stat."""
    tags: list[str] | None = None
    """Tags associated with this stat for filtering or categorization."""
    updated_at: str
    """Timestamp when the global stat item was last updated. Format: ISO 8601 (RFC 3339)."""
    value: float
    """The aggregated stat value across all users."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GlobalStatItemInfo":
        return cls(
            created_at=d.get("createdAt"),
            global_aggregation_method=d.get("globalAggregationMethod"),
            namespace=d.get("namespace"),
            stat_code=d.get("statCode"),
            stat_name=d.get("statName"),
            tags=d.get("tags", []),
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.global_aggregation_method is not None:
            out["globalAggregationMethod"] = self.global_aggregation_method
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.stat_code is not None:
            out["statCode"] = self.stat_code
        if self.stat_name is not None:
            out["statName"] = self.stat_name
        if self.tags is not None:
            out["tags"] = self.tags
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
