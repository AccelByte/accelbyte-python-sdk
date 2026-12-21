# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbinaryinforesponse_model import ModelsBinaryInfoResponse
from .modelsttlconfigdto_model import ModelsTTLConfigDTO


@dataclass(kw_only=True)
class ModelsGameBinaryRecordAdminResponse:
    """Admin view of a game binary record including metadata, binary info, and TTL configuration."""

    binary_info: ModelsBinaryInfoResponse | None = None
    created_at: str
    """Timestamp of record creation. Format: ISO 8601."""
    key: str
    """Unique key identifying the game binary record."""
    namespace: str
    """Namespace of the game"""
    set_by: str | None = None
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for game binary record"""
    ttl_config: ModelsTTLConfigDTO | None = None
    """TTL configuration for the game record"""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameBinaryRecordAdminResponse":
        return cls(
            binary_info=ModelsBinaryInfoResponse.from_dict(d["binary_info"])
            if d.get("binary_info")
            else None,
            created_at=d.get("created_at"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
            ttl_config=ModelsTTLConfigDTO.from_dict(d["ttl_config"])
            if d.get("ttl_config")
            else None,
            updated_at=d.get("updated_at"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.binary_info is not None:
            out["binary_info"] = self.binary_info.to_dict()
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.key is not None:
            out["key"] = self.key
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.tags is not None:
            out["tags"] = self.tags
        if self.ttl_config is not None:
            out["ttl_config"] = self.ttl_config.to_dict()
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
