# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class NotificationProcessResult:
    """Result of processing an IAP payment notification, including status and any error details."""

    code: str | None = None
    """Error or result code from processing this notification."""
    custom_param: dict[str, Any] | None = None
    """Custom parameters associated with this notification result."""
    severity: int | None = None
    """Severity level of the notification result."""
    status: str | None = None
    """Processing status of this notification."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "NotificationProcessResult":
        return cls(
            code=d.get("code"),
            custom_param=d.get("customParam"),
            severity=d.get("severity"),
            status=d.get("status"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.custom_param is not None:
            out["customParam"] = self.custom_param
        if self.severity is not None:
            out["severity"] = self.severity
        if self.status is not None:
            out["status"] = self.status
        return out
