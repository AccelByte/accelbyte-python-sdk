# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsErrorDetails:
    """Detailed error information returned for a failed operation."""

    error_code: int
    """Numeric error code for the failure."""
    error_message: str
    """Human-readable explanation of the failure."""
    third_party_reference_id: str | None = None
    """Reference identifier returned by the third-party platform."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsErrorDetails":
        return cls(
            error_code=d.get("errorCode"),
            error_message=d.get("errorMessage"),
            third_party_reference_id=d.get("thirdPartyReferenceId"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.error_code is not None:
            out["errorCode"] = self.error_code
        if self.error_message is not None:
            out["errorMessage"] = self.error_message
        if self.third_party_reference_id is not None:
            out["thirdPartyReferenceId"] = self.third_party_reference_id
        return out
