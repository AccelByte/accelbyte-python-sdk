# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIDevelopmentServerConfigurationGetResponse:
    """Development server configuration returned by the API."""

    command_line_arguments: str
    """Command-line arguments passed to the development server process."""
    created_at: str | None = None
    expires_at: str | None = None
    image_id: str
    """Unique identifier for the image used by the development server configuration."""
    name: str
    """Name of the development server configuration."""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "APIDevelopmentServerConfigurationGetResponse":
        return cls(
            command_line_arguments=d.get("commandLineArguments"),
            created_at=d.get("createdAt"),
            expires_at=d.get("expiresAt"),
            image_id=d.get("imageId"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.command_line_arguments is not None:
            out["commandLineArguments"] = self.command_line_arguments
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.expires_at is not None:
            out["expiresAt"] = self.expires_at
        if self.image_id is not None:
            out["imageId"] = self.image_id
        if self.name is not None:
            out["name"] = self.name
        return out
