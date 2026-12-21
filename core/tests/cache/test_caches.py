# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import pytest
from accelbyte_sdk.core.cache.noop_cache import NoOpCache
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache


async def test_noop_cache_always_misses():
    c = NoOpCache()
    await c.set("k", b"v", ttl=60.0)
    assert await c.get("k") is None
    assert await c.has("k") is False
    assert await c.size() == 0


async def test_in_memory_cache_basic():
    c = InMemoryCache()
    await c.set("k", b"hello", ttl=60.0)
    assert await c.get("k") == b"hello"
    assert await c.has("k") is True
    assert await c.size() == 1


async def test_in_memory_cache_miss():
    c = InMemoryCache()
    assert await c.get("missing") is None


async def test_in_memory_cache_remove():
    c = InMemoryCache()
    await c.set("k", b"v", ttl=60.0)
    await c.remove("k")
    assert await c.get("k") is None


async def test_in_memory_cache_clear():
    c = InMemoryCache()
    await c.set("a", b"1", ttl=60.0)
    await c.set("b", b"2", ttl=60.0)
    await c.clear()
    assert await c.size() == 0


async def test_in_memory_cache_ttl_expiry():
    c = InMemoryCache()
    await c.set("k", b"v", ttl=0.01)
    await asyncio.sleep(0.05)
    assert await c.get("k") is None


async def test_in_memory_cache_lru_eviction():
    c = InMemoryCache(max_entries=2)
    await c.set("a", b"1", ttl=60.0)
    await c.set("b", b"2", ttl=60.0)
    await c.set("c", b"3", ttl=60.0)
    assert await c.size() == 2
    assert await c.get("a") is None


async def test_in_memory_cache_ttl_zero_never_expires():
    import asyncio
    cache = InMemoryCache()
    await cache.set("k", b"v", 0)
    await asyncio.sleep(0.01)
    assert await cache.get("k") == b"v"
    assert await cache.has("k")
