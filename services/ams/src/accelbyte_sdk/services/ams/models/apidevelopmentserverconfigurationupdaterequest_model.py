# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIDevelopmentServerConfigurationUpdateRequest:
    """Request body for updating a development server configuration."""

    command_line_arguments: str | None = None
    """Command-line arguments passed to the development server process."""
    expires_at: str | None = None

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "APIDevelopmentServerConfigurationUpdateRequest":
        return cls(
            command_line_arguments=d.get("commandLineArguments"),
            expires_at=d.get("expiresAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.command_line_arguments is not None:
            out["commandLineArguments"] = self.command_line_arguments
        if self.expires_at is not None:
            out["expiresAt"] = self.expires_at
        return out
