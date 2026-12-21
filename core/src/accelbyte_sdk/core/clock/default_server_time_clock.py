# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
import asyncio
import json
import re
import time
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from accelbyte_sdk.core.interfaces.config_provider import ConfigProvider
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.interfaces.scheduler import Scheduler, SchedulerHandle
from accelbyte_sdk.core.interfaces.server_time_clock import ServerTimeClock
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.result import AccelByteError

TIME_PATH = "/basic/v1/public/misc/time"
RESYNC_INTERVAL_S = 3600.0
NOT_SYNCED_WARNING = "Server time not synced — telemetry timestamps and TOTP will be inaccurate"

_FRACTION = re.compile(r"(\.\d{6})\d+")


def _parse_time(value: str) -> datetime:
    text = _FRACTION.sub(r"\1", value.strip())
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    parsed = datetime.fromisoformat(text)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


class DefaultServerTimeClock(ServerTimeClock):
    """Server-corrected UTC time with monotonic drift tracking.

    sync() calls the public time endpoint (no auth), stores the server time
    against the monotonic clock, and schedules a re-sync every hour. now()
    never raises: before the first successful sync it returns the local UTC time
    and logs a warning.
    """

    def __init__(
        self,
        http_client: HttpClient,
        config: ConfigProvider,
        debugger: Debugger,
        scheduler: Scheduler | None = None,
        resync_interval: float = RESYNC_INTERVAL_S,
        monotonic: Callable[[], float] = time.monotonic,
    ) -> None:
        self._http = http_client
        self._config = config
        self._debugger = debugger
        self._scheduler = scheduler
        self._resync_interval = resync_interval
        self._monotonic = monotonic
        self._server_at_sync: datetime | None = None
        self._mono_at_sync = 0.0
        self._last_synced_at: datetime | None = None
        self._lock = asyncio.Lock()
        self._resync_handle: SchedulerHandle | None = None

    def now(self) -> datetime:
        if self._server_at_sync is None:
            self._debugger.warn(NOT_SYNCED_WARNING)
            return datetime.now(timezone.utc)
        return self._server_at_sync + timedelta(seconds=self._monotonic() - self._mono_at_sync)

    def is_synced(self) -> bool:
        return self._server_at_sync is not None

    def last_synced_at(self) -> datetime | None:
        return self._last_synced_at

    async def sync(self) -> datetime:
        """Fetch server time. Raises AccelByteError on failure (callers that
        fire-and-forget use :meth:`sync_quietly`)."""
        async with self._lock:
            url = self._config.base_url().rstrip("/") + TIME_PATH
            result = await self._http.send(HttpRequest(method="GET", url=url, headers={"Accept": "application/json"}))
            if result.is_err():
                raise AccelByteError(result.err)  # type: ignore[arg-type]
            resp = result.ok
            assert resp is not None
            if not 200 <= resp.status_code < 300:
                raise AccelByteError(ErrorContext(
                    ErrorKind.SERVER_ERROR if resp.status_code >= 500 else ErrorKind.CLIENT_ERROR,
                    f"server time sync failed: HTTP {resp.status_code}",
                ))
            try:
                server = _parse_time(json.loads(resp.body)["currentTime"])
            except (ValueError, KeyError, TypeError) as e:
                raise AccelByteError(ErrorContext(
                    ErrorKind.PARSE_ERROR, f"server time response unparseable: {e}", cause=e,
                )) from e
            self._server_at_sync = server
            self._mono_at_sync = self._monotonic()
            self._last_synced_at = datetime.now(timezone.utc)
            self._schedule_resync()
            return server

    async def sync_quietly(self) -> None:
        """Fire-and-forget variant: failures are logged, never raised."""
        try:
            await self.sync()
        except Exception as e:  # noqa: BLE001
            self._debugger.warn(f"server time sync failed: {e}")

    def _schedule_resync(self) -> None:
        if self._scheduler is None:
            return
        if self._resync_handle is not None:
            self._resync_handle.cancel()
        self._resync_handle = self._scheduler.schedule_once(self._resync_interval, self._resync)

    async def _resync(self) -> None:
        self._resync_handle = None
        try:
            await self.sync()
        except Exception as e:  # noqa: BLE001
            self._debugger.warn(f"server time re-sync failed: {e}")
            self._schedule_resync()

    def close(self) -> None:
        if self._resync_handle is not None:
            self._resync_handle.cancel()
            self._resync_handle = None

