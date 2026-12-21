# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.types.log_field import LogField


class Debugger(Protocol):
    @abstractmethod
    def trace(self, msg: str, *fields: LogField) -> None: ...

    @abstractmethod
    def debug(self, msg: str, *fields: LogField) -> None: ...

    @abstractmethod
    def info(self, msg: str, *fields: LogField) -> None: ...

    @abstractmethod
    def warn(self, msg: str, *fields: LogField) -> None: ...

    @abstractmethod
    def error(self, msg: str, *fields: LogField) -> None: ...

    # Added after the 5 log methods: default bodies keep older implementations valid.
    def set_level(self, level: LogLevel) -> None:
        """Change the minimum level at runtime. Default: ignored."""

    def level(self) -> LogLevel:
        """Current minimum level, used to skip building traffic log strings.

        Default TRACE: an implementation that does not report a level is asked for everything.
        """
        return LogLevel.TRACE
