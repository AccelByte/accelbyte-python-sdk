# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsbinaryinforesponse_model import ModelsBinaryInfoResponse


@dataclass(kw_only=True)
class ModelsPlayerBinaryRecordResponse:
    """Player binary record details including binary info and metadata."""

    binary_info: ModelsBinaryInfoResponse | None = None
    created_at: str
    """Timestamp of record creation. Format: ISO 8601."""
    is_public: bool
    """Whether the record is publicly readable by other users."""
    key: str
    """Player binary record identifier"""
    namespace: str
    """Namespace of the game"""
    set_by: str | None = None
    """Specifies which party can update the record. Valid values: CLIENT, SERVER."""
    tags: list[str] | None = None
    """Tagging for player binary record"""
    updated_at: str
    """Timestamp when the record was last updated. Format: ISO 8601."""
    user_id: str
    """User ID who owns the binary record"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPlayerBinaryRecordResponse":
        return cls(
            binary_info=ModelsBinaryInfoResponse.from_dict(d["binary_info"])
            if d.get("binary_info")
            else None,
            created_at=d.get("created_at"),
            is_public=d.get("is_public"),
            key=d.get("key"),
            namespace=d.get("namespace"),
            set_by=d.get("set_by"),
            tags=d.get("tags", []),
            updated_at=d.get("updated_at"),
            user_id=d.get("user_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.binary_info is not None:
            out["binary_info"] = self.binary_info.to_dict()
        if self.created_at is not None:
            out["created_at"] = self.created_at
        if self.is_public is not None:
            out["is_public"] = self.is_public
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
        if self.user_id is not None:
            out["user_id"] = self.user_id
        return out
