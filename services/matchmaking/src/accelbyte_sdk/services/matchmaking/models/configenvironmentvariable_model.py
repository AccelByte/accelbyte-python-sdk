# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ConfigEnvironmentVariable:
    """An environment variable used to configure the service, including its name, default value, and current effective value."""

    actual_value: str | None = None
    """The effective value of the environment variable as resolved at runtime."""
    default_value: str | None = None
    """The default value of the environment variable when not explicitly set."""
    description: str | None = None
    """Human-readable description of what this environment variable controls."""
    name: str
    """Name of the environment variable."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ConfigEnvironmentVariable":
        return cls(
            actual_value=d.get("actualValue"),
            default_value=d.get("defaultValue"),
            description=d.get("description"),
            name=d.get("name"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.actual_value is not None:
            out["actualValue"] = self.actual_value
        if self.default_value is not None:
            out["defaultValue"] = self.default_value
        if self.description is not None:
            out["description"] = self.description
        if self.name is not None:
            out["name"] = self.name
        return out
