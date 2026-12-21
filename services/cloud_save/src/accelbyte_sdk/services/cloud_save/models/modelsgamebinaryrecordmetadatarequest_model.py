# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsttlconfigdto_model import ModelsTTLConfigDTO


@dataclass(kw_only=True)
class ModelsGameBinaryRecordMetadataRequest:
    """Request body for updating game binary record metadata."""

    set_by: str
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for game binary record"""
    ttl_config: ModelsTTLConfigDTO | None = None
    """TTL configuration for the game record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameBinaryRecordMetadataRequest":
        return cls(
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
            ttl_config=ModelsTTLConfigDTO.from_dict(d["ttl_config"])
            if d.get("ttl_config")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.tags is not None:
            out["tags"] = self.tags
        if self.ttl_config is not None:
            out["ttl_config"] = self.ttl_config.to_dict()
        return out
