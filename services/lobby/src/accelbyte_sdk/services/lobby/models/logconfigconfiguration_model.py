# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LogconfigConfiguration:
    """Log configuration for the service, controlling log level, database log level, slow query threshold, and socket logging."""

    log_level: str | None = None
    """Log level for the application."""
    log_level_db: str | None = None
    """Log level for database queries."""
    slow_query_threshold: int | None = None
    """Threshold in milliseconds above which the system marks database queries as slow."""
    socket_log_enabled: bool | None = None
    """Whether socket-level logging is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LogconfigConfiguration":
        return cls(
            log_level=d.get("logLevel"),
            log_level_db=d.get("logLevelDB"),
            slow_query_threshold=d.get("slowQueryThreshold"),
            socket_log_enabled=d.get("socketLogEnabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.log_level is not None:
            out["logLevel"] = self.log_level
        if self.log_level_db is not None:
            out["logLevelDB"] = self.log_level_db
        if self.slow_query_threshold is not None:
            out["slowQueryThreshold"] = self.slow_query_threshold
        if self.socket_log_enabled is not None:
            out["socketLogEnabled"] = self.socket_log_enabled
        return out
