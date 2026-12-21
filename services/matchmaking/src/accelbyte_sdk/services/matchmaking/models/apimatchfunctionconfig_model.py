# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class APIMatchFunctionConfig:
    """Configuration for a registered match function, including its name and service address."""

    match_function: str
    """Name of the match function."""
    service_app_name: str | None = None
    """Name of the service application hosting this match function."""
    url: str
    """URL of the gRPC service implementing this match function."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchFunctionConfig":
        return cls(
            match_function=d.get("match_function"),
            service_app_name=d.get("serviceAppName"),
            url=d.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.match_function is not None:
            out["match_function"] = self.match_function
        if self.service_app_name is not None:
            out["serviceAppName"] = self.service_app_name
        if self.url is not None:
            out["url"] = self.url
        return out
