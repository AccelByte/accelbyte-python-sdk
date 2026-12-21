# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
from unittest.mock import MagicMock
from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler


async def test_schedule_once_fires():
    scheduler = DefaultScheduler()
    fired = []
    async def fn(): fired.append(1)
    scheduler.schedule_once(0.01, fn)
    await asyncio.sleep(0.05)
    assert fired == [1]
    await scheduler.dispose()


async def test_schedule_once_cancel():
    scheduler = DefaultScheduler()
    fired = []
    async def fn(): fired.append(1)
    handle = scheduler.schedule_once(0.1, fn)
    handle.cancel()
    await asyncio.sleep(0.15)
    assert fired == []
    await scheduler.dispose()


async def test_schedule_repeating():
    scheduler = DefaultScheduler()
    fired = []

    async def fn():
        fired.append(1)

    handle = scheduler.schedule(0.05, fn)
    await asyncio.sleep(0.2)
    handle.cancel()
    assert len(fired) >= 3
    await scheduler.dispose()


async def test_repeating_task_survives_exception_and_logs_it():
    debugger = MagicMock()
    scheduler = DefaultScheduler(debugger=debugger)
    calls = []

    async def fn():
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("flaky")

    handle = scheduler.schedule(0.02, fn)
    # Generous window: a GC pause after the whole suite is collected must not starve it.
    for _ in range(100):
        if len(calls) >= 3:
            break
        await asyncio.sleep(0.02)
    handle.cancel()
    assert len(calls) >= 3
    debugger.error.assert_called_once()
    assert "flaky" in debugger.error.call_args.args[0]
    await scheduler.dispose()


async def test_schedule_once_exception_is_logged():
    debugger = MagicMock()
    scheduler = DefaultScheduler(debugger=debugger)

    async def fn():
        raise RuntimeError("boom")

    scheduler.schedule_once(0.01, fn)
    await asyncio.sleep(0.05)
    debugger.error.assert_called_once()
    assert "boom" in debugger.error.call_args.args[0]
    await scheduler.dispose()


async def test_exception_without_debugger_goes_to_loop_exception_handler():
    loop = asyncio.get_running_loop()
    seen = []
    loop.set_exception_handler(lambda _loop, ctx: seen.append(ctx))
    try:
        scheduler = DefaultScheduler()

        async def fn():
            raise RuntimeError("boom")

        scheduler.schedule_once(0.01, fn)
        await asyncio.sleep(0.05)
        assert len(seen) == 1
        assert isinstance(seen[0]["exception"], RuntimeError)
        await scheduler.dispose()
    finally:
        loop.set_exception_handler(None)
