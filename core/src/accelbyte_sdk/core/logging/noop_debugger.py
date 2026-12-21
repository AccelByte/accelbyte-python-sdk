# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.interfaces import Debugger
from accelbyte_sdk.core.types import LogField, LogLevel


class NoOpDebugger(Debugger):
    def trace(self, msg: str, *fields: LogField) -> None:
        pass

    def debug(self, msg: str, *fields: LogField) -> None:
        pass

    def info(self, msg: str, *fields: LogField) -> None:
        pass

    def warn(self, msg: str, *fields: LogField) -> None:
        pass

    def error(self, msg: str, *fields: LogField) -> None:
        pass

    def set_level(self, level: LogLevel) -> None:
        pass

    def level(self) -> LogLevel:
        return LogLevel.OFF
