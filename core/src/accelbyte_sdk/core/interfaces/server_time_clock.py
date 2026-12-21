# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from datetime import datetime


class ServerTimeClock(Protocol):
    @abstractmethod
    def now(self) -> datetime: ...

    @abstractmethod
    async def sync(self) -> datetime:
        """Fetch server time; raises on failure when awaited."""
        ...

    @abstractmethod
    def is_synced(self) -> bool: ...

    @abstractmethod
    def last_synced_at(self) -> datetime | None: ...
