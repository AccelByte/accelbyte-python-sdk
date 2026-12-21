# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelspreviewurl_model import ModelsPreviewURL


@dataclass(kw_only=True)
class ModelsGetContentPreviewResponse:
    """Response containing the preview data and URL for UGC content."""

    preview: str
    """Preview is legacy code, please use Screenshot instead"""
    preview_url: ModelsPreviewURL | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsGetContentPreviewResponse":
        return cls(
            preview=d.get("preview"),
            preview_url=ModelsPreviewURL.from_dict(d["previewURL"])
            if d.get("previewURL")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.preview is not None:
            out["preview"] = self.preview
        if self.preview_url is not None:
            out["previewURL"] = self.preview_url.to_dict()
        return out
