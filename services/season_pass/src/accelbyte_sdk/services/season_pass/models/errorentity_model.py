# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .permission_model import Permission


@dataclass(kw_only=True)
class ErrorEntity:
    """Error response envelope containing the error code, message, and optional permission information."""

    dev_stack_trace: str | None = None
    """Internal server error stack trace in configured environment"""
    error_code: int
    """Numeric error code"""
    error_message: str
    """Human-readable description of the error."""
    message_variables: dict[str, str] | None = None
    """Key-value pairs substituted into the error message template."""
    required_permission: Permission | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ErrorEntity":
        return cls(
            dev_stack_trace=d.get("devStackTrace"),
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            message_variables=d.get("messageVariables"),
            required_permission=Permission.from_dict(d["requiredPermission"])
            if d.get("requiredPermission")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.dev_stack_trace is not None:
            out["devStackTrace"] = self.dev_stack_trace
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        if self.required_permission is not None:
            out["requiredPermission"] = self.required_permission.to_dict()
        return out
