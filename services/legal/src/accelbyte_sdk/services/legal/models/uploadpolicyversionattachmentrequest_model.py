# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UploadPolicyVersionAttachmentRequest:
    """Request to start a policy version attachment upload, specifying the content type and checksum."""

    content_md5: str | None = None
    """Base64-encoded MD5 checksum of the attachment content for integrity verification."""
    content_type: str | None = None
    """MIME content type for the attachment."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "UploadPolicyVersionAttachmentRequest":
        return cls(
            content_md5=d.get("contentMD5"),
            content_type=d.get("contentType"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.content_md5 is not None:
            out["contentMD5"] = self.content_md5
        if self.content_type is not None:
            out["contentType"] = self.content_type
        return out
