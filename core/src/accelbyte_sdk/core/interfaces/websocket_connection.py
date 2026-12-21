# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from collections.abc import Callable
from accelbyte_sdk.core.types.enums import WSState


class WebSocketConnection(Protocol):
    @abstractmethod
    async def connect(self, url: str, headers: dict[str, str]) -> None: ...

    @abstractmethod
    async def send(self, text: str) -> None: ...

    @abstractmethod
    async def send_binary(self, data: bytes) -> None: ...

    @abstractmethod
    async def close(self) -> None: ...

    @abstractmethod
    def state(self) -> WSState: ...

    @abstractmethod
    def add_connect_listener(self, listener_id: str, fn: Callable[[], None]) -> None: ...

    @abstractmethod
    def remove_connect_listener(self, listener_id: str) -> None: ...

    @abstractmethod
    def add_message_listener(self, listener_id: str, fn: Callable[[str], None]) -> None: ...

    @abstractmethod
    def remove_message_listener(self, listener_id: str) -> None: ...

    @abstractmethod
    def add_error_listener(self, listener_id: str, fn: Callable[[Exception], None]) -> None: ...

    @abstractmethod
    def remove_error_listener(self, listener_id: str) -> None: ...

    @abstractmethod
    def add_close_listener(self, listener_id: str, fn: Callable[[int, str], None]) -> None: ...

    @abstractmethod
    def remove_close_listener(self, listener_id: str) -> None: ...
