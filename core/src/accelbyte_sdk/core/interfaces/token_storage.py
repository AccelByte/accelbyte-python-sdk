# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from accelbyte_sdk.core.types.token_data import StoredTokenData


class TokenStorage(Protocol):
    """Persistent storage for refresh tokens.

    The SDK passes plaintext refresh token values to save(). Implementations
    that write to disk, a database, or any durable medium MUST encrypt
    StoredTokenData at rest. InMemoryTokenStorage (the default) keeps data for
    the process only and never writes to disk. NoOpTokenStorage discards all
    data and is suitable only for testing or callers that want no retention.
    """

    @abstractmethod
    async def save(self, key: str, data: StoredTokenData) -> None: ...

    @abstractmethod
    async def load(self, key: str) -> StoredTokenData | None: ...

    @abstractmethod
    async def delete(self, key: str) -> None: ...
