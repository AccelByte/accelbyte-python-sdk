# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPreviewMetadata:
    """Metadata describing the format of the content preview file."""

    preview_content_type: str
    """MIME format of the preview."""
    preview_file_extension: str
    """Extension used to determine the preview file format, such as jpg or png."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPreviewMetadata":
        return cls(
            preview_content_type=d.get("previewContentType"),
            preview_file_extension=d.get("previewFileExtension"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.preview_content_type is not None:
            out["previewContentType"] = self.preview_content_type
        if self.preview_file_extension is not None:
            out["previewFileExtension"] = self.preview_file_extension
        return out
