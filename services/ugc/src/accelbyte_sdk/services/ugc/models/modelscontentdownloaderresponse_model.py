# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsContentDownloaderResponse:
    """Record of a user who downloaded a content entry."""

    content_id: str
    """Unique identifier for the content."""
    created_time: str
    """Download timestamp in ISO 8601 (RFC 3339) format."""
    downloaded_by: str
    """Identifier of the user who downloaded the content."""
    namespace: str
    """Namespace the content belongs to."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsContentDownloaderResponse":
        return cls(
            content_id=d.get("contentId"),
            created_time=d.get("createdTime"),
            downloaded_by=d.get("downloadedBy"),
            namespace=d.get("namespace"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_id is not None:
            out["contentId"] = self.content_id
        if self.created_time is not None:
            out["createdTime"] = self.created_time
        if self.downloaded_by is not None:
            out["downloadedBy"] = self.downloaded_by
        if self.namespace is not None:
            out["namespace"] = self.namespace
        return out
