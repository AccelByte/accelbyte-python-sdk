# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsttlconfigdto_model import ModelsTTLConfigDTO


@dataclass(kw_only=True)
class ModelsAdminConcurrentRecordRequest:
    """Admin OCC write data. Includes the new record value, the `updatedAt` precondition for concurrency control, and optional record configuration."""

    set_by: str
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for the record"""
    ttl_config: ModelsTTLConfigDTO | None = None
    """TTL configuration for the game record"""
    updated_at: str
    """Precondition for concurrent request, updatedAt should be the same as record's updatedAt"""
    value: dict[str, Any]
    """Record data, should be in valid json format"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminConcurrentRecordRequest":
        return cls(
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
            ttl_config=ModelsTTLConfigDTO.from_dict(d["ttl_config"])
            if d.get("ttl_config")
            else None,
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.tags is not None:
            out["tags"] = self.tags
        if self.ttl_config is not None:
            out["ttl_config"] = self.ttl_config.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
