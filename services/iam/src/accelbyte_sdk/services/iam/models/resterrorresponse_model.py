# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .restpermission_model import RestPermission


@dataclass(kw_only=True)
class RestErrorResponse:
    """Standard error response returned when an operation fails."""

    error_code: int
    """AccelByte numeric error code identifying the error type."""
    error_message: str
    """Human-readable description of the error."""
    message_variables: dict[str, str] | None = None
    """Key-value variables for constructing the error message."""
    required_permission: RestPermission | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RestErrorResponse":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            message_variables=d.get("messageVariables"),
            required_permission=RestPermission.from_dict(d["requiredPermission"])
            if d.get("requiredPermission")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.message_variables is not None:
            out["messageVariables"] = self.message_variables
        if self.required_permission is not None:
            out["requiredPermission"] = self.required_permission.to_dict()
        return out
