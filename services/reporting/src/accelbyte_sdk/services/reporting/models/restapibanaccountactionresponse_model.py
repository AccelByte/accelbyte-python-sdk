# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RestapiBanAccountActionResponse:
    """Ban account action result returned after applying the ban."""

    comment: str | None = None
    """Ban comment"""
    duration: int
    """Ban duration in minutes, -1 means unlimited duration"""
    reason: str
    """Ban reason"""
    skip_notif: bool
    """Skip notification for banned user (e.g. email notification)"""
    type_: str
    """Ban type"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestapiBanAccountActionResponse":
        return cls(
            comment=d.get("comment"),
            duration=d.get("duration"),
            reason=d.get("reason"),
            skip_notif=d.get("skipNotif"),
            type_=d.get("type"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.comment is not None:
            out["comment"] = self.comment
        if self.duration is not None:
            out["duration"] = self.duration
        if self.reason is not None:
            out["reason"] = self.reason
        if self.skip_notif is not None:
            out["skipNotif"] = self.skip_notif
        if self.type_ is not None:
            out["type"] = self.type_
        return out
