# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import sys
from datetime import datetime, timezone
from accelbyte_sdk.core.interfaces import Debugger
from accelbyte_sdk.core.types import LogField, LogLevel


def _redact(field: LogField) -> str:
    if field.key.lower() == "authorization":
        return f"{field.key}=Bearer ***"
    return f"{field.key}={field.value}"


class ConsoleDebugger(Debugger):
    def __init__(self, level: LogLevel = LogLevel.WARN) -> None:
        self._level = level

    def set_level(self, level: LogLevel) -> None:
        self._level = level

    def level(self) -> LogLevel:
        return self._level

    def _write(self, level: LogLevel, msg: str, *fields: LogField) -> None:
        if level < self._level:
            return
        ts = datetime.now(timezone.utc).isoformat()
        field_str = " ".join(_redact(f) for f in fields)
        line = f"[{level.name}] {ts} {msg}"
        if field_str:
            line += f" {field_str}"
        print(line, file=sys.stdout)

    def trace(self, msg: str, *fields: LogField) -> None:
        self._write(LogLevel.TRACE, msg, *fields)

    def debug(self, msg: str, *fields: LogField) -> None:
        self._write(LogLevel.DEBUG, msg, *fields)

    def info(self, msg: str, *fields: LogField) -> None:
        self._write(LogLevel.INFO, msg, *fields)

    def warn(self, msg: str, *fields: LogField) -> None:
        self._write(LogLevel.WARN, msg, *fields)

    def error(self, msg: str, *fields: LogField) -> None:
        self._write(LogLevel.ERROR, msg, *fields)
