# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
from collections.abc import Callable, Awaitable
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.interfaces.scheduler import Scheduler, SchedulerHandle


class _Handle(SchedulerHandle):
    def __init__(self, task: asyncio.Task) -> None:
        self._task = task

    def cancel(self) -> None:
        self._task.cancel()


class DefaultScheduler(Scheduler):
    def __init__(self, debugger: Debugger | None = None) -> None:
        self._debugger = debugger
        self._tasks: list[asyncio.Task] = []

    async def _invoke(self, fn: Callable[[], Awaitable[None]]) -> None:
        # Report and swallow: an exception must not kill a repeating task.
        try:
            await fn()
        except Exception as e:
            if self._debugger is not None:
                self._debugger.error(f"[SCHEDULER] scheduled task raised: {e!r}")
            else:
                asyncio.get_running_loop().call_exception_handler({
                    "message": "[SCHEDULER] scheduled task raised",
                    "exception": e,
                })

    def _register(self, task: asyncio.Task) -> asyncio.Task:
        self._tasks.append(task)
        def _cleanup(t: asyncio.Task) -> None:
            try:
                self._tasks.remove(t)
            except ValueError:
                pass
        task.add_done_callback(_cleanup)
        return task

    def schedule_once(self, delay: float, fn: Callable[[], Awaitable[None]]) -> SchedulerHandle:
        async def _run():
            await asyncio.sleep(delay)
            await self._invoke(fn)

        return _Handle(self._register(asyncio.ensure_future(_run())))

    def schedule(self, interval: float, fn: Callable[[], Awaitable[None]]) -> SchedulerHandle:
        async def _run():
            while True:
                await asyncio.sleep(interval)
                await self._invoke(fn)

        return _Handle(self._register(asyncio.ensure_future(_run())))

    async def dispose(self) -> None:
        for t in self._tasks:
            t.cancel()
        await asyncio.gather(*self._tasks, return_exceptions=True)
        self._tasks.clear()
