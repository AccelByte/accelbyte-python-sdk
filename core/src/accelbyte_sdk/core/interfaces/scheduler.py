# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from collections.abc import Callable, Awaitable


class SchedulerHandle(Protocol):
    @abstractmethod
    def cancel(self) -> None: ...


class Scheduler(Protocol):
    @abstractmethod
    def schedule(self, interval: float, fn: Callable[[], Awaitable[None]]) -> SchedulerHandle: ...

    @abstractmethod
    def schedule_once(self, delay: float, fn: Callable[[], Awaitable[None]]) -> SchedulerHandle: ...

    @abstractmethod
    async def dispose(self) -> None: ...
