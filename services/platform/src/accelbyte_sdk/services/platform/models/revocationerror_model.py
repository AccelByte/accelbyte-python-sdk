# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class RevocationError:
    """Error details from a revocation operation."""

    code: int | None = None
    """Error code"""
    http_status: int | None = None
    """HTTP status code returned by the revocation operation."""
    message: str | None = None
    """Error message"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RevocationError":
        return cls(
            code=d.get("code"),
            http_status=d.get("httpStatus"),
            message=d.get("message"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.code is not None:
            out["code"] = self.code
        if self.http_status is not None:
            out["httpStatus"] = self.http_status
        if self.message is not None:
            out["message"] = self.message
        return out
