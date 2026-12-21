# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbinaryinforesponse_model import ModelsBinaryInfoResponse


@dataclass(kw_only=True)
class ModelsGameBinaryRecordResponse:
    """Game binary record details including binary info and metadata."""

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
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGameBinaryRecordResponse":
        return cls(
            binary_info=ModelsBinaryInfoResponse.from_dict(d["binary_info"])
            if d.get("binary_info")
            else None,
            created_at=d.get("created_at"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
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
        if self.updated_at is not None:
            out["updated_at"] = self.updated_at
        return out
