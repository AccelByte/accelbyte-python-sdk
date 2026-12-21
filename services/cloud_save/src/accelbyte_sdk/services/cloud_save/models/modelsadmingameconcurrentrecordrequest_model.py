# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsttlconfigdto_model import ModelsTTLConfigDTO


@dataclass(kw_only=True)
class ModelsAdminGameConcurrentRecordRequest:
    """Admin OCC write data for game records. Includes the new record value, the `updatedAt` precondition for concurrency control, and optional tags and TTL configuration."""

    tags: list[str] | None = None
    """Tagging for admin game record"""
    ttl_config: ModelsTTLConfigDTO | None = None
    """TTL configuration for the admin game record"""
    updated_at: str
    """Precondition for concurrent request, updatedAt should be the same as record's updatedAt"""
    value: dict[str, Any]
    """Admin game record data, should be in valid json format"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsAdminGameConcurrentRecordRequest":
        return cls(
            tags=d.get("tags", []),
            ttl_config=ModelsTTLConfigDTO.from_dict(d["ttl_config"])
            if d.get("ttl_config")
            else None,
            updated_at=d.get("updatedAt"),
            value=d.get("value"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.tags is not None:
            out["tags"] = self.tags
        if self.ttl_config is not None:
            out["ttl_config"] = self.ttl_config.to_dict()
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.value is not None:
            out["value"] = self.value
        return out
