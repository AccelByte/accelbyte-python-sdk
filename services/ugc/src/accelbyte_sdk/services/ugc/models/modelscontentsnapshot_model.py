# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContentSnapshot:
    """Snapshot metadata for a content file, including its URL and file extension."""

    file_extension: str
    """File extension of the snapshot file."""
    name: str
    """Name of the content snapshot."""
    url: str
    """URL of the content snapshot file."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentSnapshot":
        return cls(
            file_extension=d.get("fileExtension"),
            name=d.get("name"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.name is not None:
            out["name"] = self.name
        if self.url is not None:
            out["url"] = self.url
        return out
