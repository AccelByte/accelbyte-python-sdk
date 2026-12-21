# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LogconfigConfiguration:
    """Logging configuration for the service."""

    log_level: str | None = None
    """Severity level threshold for log messages. Valid values: trace, debug, info, warning, error, fatal, panic."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LogconfigConfiguration":
        return cls(
            log_level=d.get("logLevel"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.log_level is not None:
            out["logLevel"] = self.log_level
        return out
