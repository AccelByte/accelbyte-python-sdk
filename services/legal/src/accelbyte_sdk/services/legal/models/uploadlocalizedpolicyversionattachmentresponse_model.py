# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class UploadLocalizedPolicyVersionAttachmentResponse:
    """Result of uploading a policy attachment, including the upload URL and storage location."""

    attachment_checksum: str | None = None
    """Checksum of the uploaded attachment for integrity verification."""
    attachment_location: str | None = None
    """Storage location URL of the uploaded attachment."""
    attachment_upload_url: str | None = None
    """Pre-signed URL to upload the attachment directly to storage."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "UploadLocalizedPolicyVersionAttachmentResponse":
        return cls(
            attachment_checksum=d.get("attachmentChecksum"),
            attachment_location=d.get("attachmentLocation"),
            attachment_upload_url=d.get("attachmentUploadUrl"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.attachment_checksum is not None:
            out["attachmentChecksum"] = self.attachment_checksum
        if self.attachment_location is not None:
            out["attachmentLocation"] = self.attachment_location
        if self.attachment_upload_url is not None:
            out["attachmentUploadUrl"] = self.attachment_upload_url
        return out
