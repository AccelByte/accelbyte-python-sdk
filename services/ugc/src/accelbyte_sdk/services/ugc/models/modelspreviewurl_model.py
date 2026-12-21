# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsPreviewURL:
    """Signed URL for downloading a content preview file."""

    source: str | None = None
    """Storage source identifier for the preview."""
    url: str | None = None
    """Signed URL for downloading the preview file."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsPreviewURL":
        return cls(
            source=d.get("source"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.source is not None:
            out["source"] = self.source
        if self.url is not None:
            out["url"] = self.url
        return out
