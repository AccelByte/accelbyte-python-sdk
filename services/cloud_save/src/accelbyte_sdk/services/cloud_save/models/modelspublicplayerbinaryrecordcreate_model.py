# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPublicPlayerBinaryRecordCreate:
    """Request body for creating a new public player binary record."""

    file_type: str
    """File extension identifying the binary format (e.g., `png`, `json`, `bin`)."""
    is_public: bool | None = None
    """Whether the record is publicly readable by other users. Defaults to `false`."""
    key: str
    """Player binary record identifier"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPublicPlayerBinaryRecordCreate":
        return cls(
            file_type=d.get("file_type"),
            is_public=d.get("is_public"),
            key=d.get("key"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.file_type is not None:
            out["file_type"] = self.file_type
        if self.is_public is not None:
            out["is_public"] = self.is_public
        if self.key is not None:
            out["key"] = self.key
        return out
