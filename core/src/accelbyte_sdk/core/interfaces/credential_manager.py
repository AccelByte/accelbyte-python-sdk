# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from collections.abc import Callable, Awaitable
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.core.types.result import Result


class CredentialManager(Protocol):
    @abstractmethod
    async def get_valid_token(self) -> Result[str]:
        ...

    @abstractmethod
    async def store_token(self, token: TokenData) -> None:
        ...

    @abstractmethod
    async def clear_token(self) -> None:
        ...

    @abstractmethod
    async def on_bearer_rejected(self, rejected_token: str | None = None) -> None:
        ...

    @abstractmethod
    def set_refresh_fn(self, fn: Callable[[str | None], Awaitable[TokenData]]) -> None:
        ...

    @abstractmethod
    def add_token_listener(self, listener_id: str, fn: Callable[[TokenData | None], None]) -> None:
        ...

    @abstractmethod
    def remove_token_listener(self, listener_id: str) -> None:
        ...

    @abstractmethod
    async def restore(self) -> None:
        ...

    async def close(self) -> None:
        pass
