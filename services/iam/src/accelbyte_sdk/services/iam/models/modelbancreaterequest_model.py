# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelBanCreateRequest:
    """Request to create a ban on a user."""

    ban: str
    """Ban type code."""
    comment: str
    """Admin comment explaining the reason for the ban."""
    end_date: str
    """Timestamp when the ban expires. Format: ISO 8601 (RFC 3339)."""
    reason: str
    """Ban reason code."""
    skip_notif: bool
    """Whether to suppress ban notification to the user."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelBanCreateRequest":
        return cls(
            ban=d.get("ban"),
            comment=d.get("comment"),
            end_date=d.get("endDate"),
            reason=d.get("reason"),
            skip_notif=d.get("skipNotif"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.ban is not None:
            out["ban"] = self.ban
        if self.comment is not None:
            out["comment"] = self.comment
        if self.end_date is not None:
            out["endDate"] = self.end_date
        if self.reason is not None:
            out["reason"] = self.reason
        if self.skip_notif is not None:
            out["skipNotif"] = self.skip_notif
        return out
