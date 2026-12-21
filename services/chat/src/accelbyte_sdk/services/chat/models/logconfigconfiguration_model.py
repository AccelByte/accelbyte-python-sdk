# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class LogconfigConfiguration:
    """Log configuration settings for the chat service."""

    internal_access_log_enabled: bool | None = None
    """Whether access logging is active for internal operations."""
    log_level: str | None = None
    """Log level for the service. Valid values: trace, debug, info, warning, error, fatal, panic."""
    log_level_db: str | None = None
    """Log level for database queries. Valid values: trace, debug, info, warning, error, fatal, panic."""
    slow_query_threshold: int | None = None
    """Threshold in nanoseconds above which the service logs database queries as slow."""
    socket_log_enabled: bool | None = None
    """Whether socket connection logging is active."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "LogconfigConfiguration":
        return cls(
            internal_access_log_enabled=d.get("internalAccessLogEnabled"),
            log_level=d.get("logLevel"),
            log_level_db=d.get("logLevelDB"),
            slow_query_threshold=d.get("slowQueryThreshold"),
            socket_log_enabled=d.get("socketLogEnabled"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.internal_access_log_enabled is not None:
            out["internalAccessLogEnabled"] = self.internal_access_log_enabled
        if self.log_level is not None:
            out["logLevel"] = self.log_level
        if self.log_level_db is not None:
            out["logLevelDB"] = self.log_level_db
        if self.slow_query_threshold is not None:
            out["slowQueryThreshold"] = self.slow_query_threshold
        if self.socket_log_enabled is not None:
            out["socketLogEnabled"] = self.socket_log_enabled
        return out
