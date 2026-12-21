# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .iampermission_model import IamPermission


@dataclass(kw_only=True)
class IamErrorResponse:
    """Error response returned by IAM authentication and authorization operations."""

    error_code: int
    """Numeric error code identifying the error."""
    error_message: str
    """Human-readable message describing the error."""
    required_permission: IamPermission | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "IamErrorResponse":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            required_permission=IamPermission.from_dict(d["requiredPermission"])
            if d.get("requiredPermission")
            else None,
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.required_permission is not None:
            out["requiredPermission"] = self.required_permission.to_dict()
        return out
