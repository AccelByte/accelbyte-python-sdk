# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiSubmitReportRequest:
    """Report submission request with category, reason, and targeted user or content."""

    additional_info: dict[str, Any] | None = None
    """Extra info about the reported user or content, in JSON format."""
    category: str
    """Report category, must select from predefined list."""
    comment: str | None = None
    """Optional comment, max 280 chars."""
    extension_category: str | None = None
    """Report extension category, must select from predefined list."""
    object_id: str | None = None
    """ID of the reported content, in UUID format. Required for UGC category."""
    object_type: str | None = None
    """Content category to report, max 64 chars. Required for UGC category."""
    reason: str
    """Reason of report, can select from predefined list, max 128 chars."""
    user_id: str
    """User ID of the user to report, in UUID4 format."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiSubmitReportRequest":
        return cls(
            additional_info=d.get("additionalInfo"),
            category=d.get("category"),
            comment=d.get("comment"),
            extension_category=d.get("extensionCategory"),
            object_id=d.get("objectId"),
            object_type=d.get("objectType"),
            reason=d.get("reason"),
            user_id=d.get("userId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.additional_info is not None:
            out["additionalInfo"] = self.additional_info
        if self.category is not None:
            out["category"] = self.category
        if self.comment is not None:
            out["comment"] = self.comment
        if self.extension_category is not None:
            out["extensionCategory"] = self.extension_category
        if self.object_id is not None:
            out["objectId"] = self.object_id
        if self.object_type is not None:
            out["objectType"] = self.object_type
        if self.reason is not None:
            out["reason"] = self.reason
        if self.user_id is not None:
            out["userId"] = self.user_id
        return out
