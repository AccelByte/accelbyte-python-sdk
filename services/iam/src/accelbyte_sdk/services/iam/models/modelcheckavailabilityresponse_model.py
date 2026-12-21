# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelCheckAvailabilityResponse:
    """Result of an availability check for a user attribute."""

    accessible: bool
    """Whether the requested value is available for use."""
    platform_error_message: dict[str, str]
    """Error message from the platform if the check failed."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelCheckAvailabilityResponse":
        return cls(
            accessible=d.get("Accessible"),
            platform_error_message=d.get("PlatformErrorMessage"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.accessible is not None:
            out["Accessible"] = self.accessible
        if self.platform_error_message is not None:
            out["PlatformErrorMessage"] = self.platform_error_message
        return out
