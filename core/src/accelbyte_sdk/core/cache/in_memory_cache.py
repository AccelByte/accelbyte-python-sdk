# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import time
from collections import OrderedDict
from accelbyte_sdk.core.interfaces.cache_manager import CacheManager


class InMemoryCache(CacheManager):
    def __init__(self, max_entries: int = 512) -> None:
        self._max = max_entries
        self._store: OrderedDict[str, tuple[bytes, float]] = OrderedDict()
        self._lock = asyncio.Lock()

    async def get(self, key: str) -> bytes | None:
        async with self._lock:
            entry = self._store.get(key)
            if entry is None:
                return None
            value, expires_at = entry
            if time.monotonic() > expires_at:
                del self._store[key]
                return None
            self._store.move_to_end(key)
            return value

    async def set(self, key: str, value: bytes, ttl: float) -> None:
        async with self._lock:
            # ttl <= 0 means no expiration (Swappable-Interfaces section 6).
            expires_at = time.monotonic() + ttl if ttl > 0 else float("inf")
            if key in self._store:
                del self._store[key]
            elif len(self._store) >= self._max:
                self._store.popitem(last=False)
            self._store[key] = (value, expires_at)

    async def remove(self, key: str) -> None:
        async with self._lock:
            self._store.pop(key, None)

    async def clear(self) -> None:
        async with self._lock:
            self._store.clear()

    async def has(self, key: str) -> bool:
        async with self._lock:
            entry = self._store.get(key)
            if entry is None:
                return False
            _, expires_at = entry
            return time.monotonic() <= expires_at

    async def size(self) -> int:
        async with self._lock:
            return len(self._store)
