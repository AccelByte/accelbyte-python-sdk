# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import threading
from datetime import datetime, timedelta, timezone
from accelbyte_sdk.core.auth.in_memory_token_storage import InMemoryTokenStorage
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.interfaces.token_storage import TokenStorage
from accelbyte_sdk.core.types.token_data import StoredTokenData


def make_data(value: str = "enc") -> StoredTokenData:
    return StoredTokenData(
        encoded_refresh_token=value,
        expires_at=datetime.now(timezone.utc) + timedelta(days=1),
    )


async def test_save_then_load_round_trip():
    s = InMemoryTokenStorage()
    data = make_data("abc")
    await s.save("refresh_token", data)
    loaded = await s.load("refresh_token")
    assert loaded == data
    assert loaded.encoded_refresh_token == "abc"


async def test_load_missing_key_returns_none():
    assert await InMemoryTokenStorage().load("missing") is None


async def test_save_overwrites_existing_key():
    s = InMemoryTokenStorage()
    await s.save("k", make_data("first"))
    await s.save("k", make_data("second"))
    assert (await s.load("k")).encoded_refresh_token == "second"


async def test_delete_removes_entry():
    s = InMemoryTokenStorage()
    await s.save("k", make_data())
    await s.delete("k")
    assert await s.load("k") is None


async def test_delete_missing_key_is_no_error():
    await InMemoryTokenStorage().delete("missing")


async def test_two_instances_do_not_share_data():
    a = InMemoryTokenStorage()
    b = InMemoryTokenStorage()
    await a.save("k", make_data("only-in-a"))
    assert await b.load("k") is None
    assert (await a.load("k")).encoded_refresh_token == "only-in-a"


async def test_is_a_token_storage():
    storage = InMemoryTokenStorage()
    for name in ("save", "load", "delete"):
        assert callable(getattr(storage, name))


async def test_noop_storage_still_available_and_discards():
    s = NoOpTokenStorage()
    await s.save("k", make_data())
    assert await s.load("k") is None


def test_concurrent_saves_from_threads_are_all_kept():
    import asyncio

    s = InMemoryTokenStorage()
    errors: list[BaseException] = []

    def worker(n: int) -> None:
        try:
            for i in range(50):
                asyncio.run(s.save(f"k-{n}-{i}", make_data(f"{n}-{i}")))
        except BaseException as e:  # pragma: no cover - only on failure
            errors.append(e)

    threads = [threading.Thread(target=worker, args=(n,)) for n in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert errors == []
    for n in range(8):
        for i in range(50):
            loaded = asyncio.run(s.load(f"k-{n}-{i}"))
            assert loaded is not None and loaded.encoded_refresh_token == f"{n}-{i}"
