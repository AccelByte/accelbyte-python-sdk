# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.interfaces.cache_manager import CacheManager


class NoOpCache(CacheManager):
    async def get(self, key: str) -> bytes | None:
        return None

    async def set(self, key: str, value: bytes, ttl: float) -> None:
        pass

    async def remove(self, key: str) -> None:
        pass

    async def clear(self) -> None:
        pass

    async def has(self, key: str) -> bool:
        return False

    async def size(self) -> int:
        return 0
