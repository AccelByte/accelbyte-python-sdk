# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUploadBinaryRecordRequest:
    """Request body for initiating a binary record upload."""

    file_type: str
    """File extension identifying the binary format (e.g., `png`, `json`, `bin`)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUploadBinaryRecordRequest":
        return cls(
            file_type=d.get("file_type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.file_type is not None:
            out["file_type"] = self.file_type
        return out
