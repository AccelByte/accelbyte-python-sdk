# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsttlconfigdto_model import ModelsTTLConfigDTO


@dataclass(kw_only=True)
class ModelsGameBinaryRecordCreate:
    """Request body for creating a new game binary record."""

    file_type: str
    """File extension identifying the binary format (e.g., `png`, `json`, `bin`)."""
    key: str
    """Game binary record identifier"""
    set_by: str
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    ttl_config: ModelsTTLConfigDTO | None = None
    """TTL configuration for the game record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameBinaryRecordCreate":
        return cls(
            file_type=d.get("file_type"),
            key=d.get("key"),
            set_by=d.get("set_by"),
            ttl_config=ModelsTTLConfigDTO.from_dict(d["ttl_config"])
            if d.get("ttl_config")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.file_type is not None:
            out["file_type"] = self.file_type
        if self.key is not None:
            out["key"] = self.key
        if self.set_by is not None:
            out["set_by"] = self.set_by
        if self.ttl_config is not None:
            out["ttl_config"] = self.ttl_config.to_dict()
        return out
