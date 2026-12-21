# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsUpdateStagingContentRequest:
    """Details for updating file details of a staged content item."""

    file_extension: str | None = None
    """File extension of the new content file (e.g. png, mp4)."""
    file_location: str
    """New storage location path for the staged content file."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsUpdateStagingContentRequest":
        return cls(
            file_extension=d.get("fileExtension"),
            file_location=d.get("fileLocation"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.file_extension is not None:
            out["fileExtension"] = self.file_extension
        if self.file_location is not None:
            out["fileLocation"] = self.file_location
        return out
