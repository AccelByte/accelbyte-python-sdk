# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json
import pytest
from datetime import datetime, timedelta, timezone
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.clock import DefaultServerTimeClock, NoOpServerTimeClock
from accelbyte_sdk.core.clock.default_server_time_clock import NOT_SYNCED_WARNING
from accelbyte_sdk.core.config import InMemorySettings
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types import AccelByteError, ErrorContext, ErrorKind, Result
from accelbyte_sdk.core.types.http_response import HttpResponse

CFG = InMemorySettings(base_url="https://x.io", client_id="c", client_secret="s")


class FakeHttp:
    def __init__(self, *responses):
        self.responses = list(responses)
        self.requests = []

    async def send(self, request):
        self.requests.append(request)
        return self.responses.pop(0)

    async def aclose(self):
        pass


def ok(ts):
    return Result.success(HttpResponse(200, body=json.dumps({"currentTime": ts}).encode()))


class SpyDebugger(NoOpDebugger):
    def __init__(self):
        self.warnings = []

    def warn(self, msg, *fields):
        self.warnings.append(msg)


class FakeScheduler:
    def __init__(self):
        self.once = []

    def schedule_once(self, delay, fn):
        handle = type("H", (), {"cancelled": False, "cancel": lambda s: setattr(s, "cancelled", True)})()
        self.once.append((delay, fn, handle))
        return handle

    def schedule(self, interval, fn):
        raise AssertionError

    async def dispose(self):
        pass


async def test_sync_hits_public_endpoint_without_auth():
    http = FakeHttp(ok("2026-01-01T00:00:00Z"))
    clock = DefaultServerTimeClock(http, CFG, NoOpDebugger())
    got = await clock.sync()
    assert got == datetime(2026, 1, 1, tzinfo=timezone.utc)
    req = http.requests[0]
    assert req.method == "GET"
    assert req.url == "https://x.io/basic/v1/public/misc/time"
    assert not any(k.lower() == "authorization" for k in req.headers)
    assert clock.is_synced()
    assert clock.last_synced_at() is not None


async def test_now_tracks_monotonic_drift():
    ticks = iter([100.0, 130.0])  # sync() reads once, now() reads once
    http = FakeHttp(ok("2026-01-01T00:00:00.123456789Z"))
    clock = DefaultServerTimeClock(http, CFG, NoOpDebugger(), monotonic=lambda: next(ticks))
    await clock.sync()
    assert clock.now() == datetime(2026, 1, 1, 0, 0, 30, 123456, tzinfo=timezone.utc)


async def test_now_before_sync_falls_back_and_warns():
    dbg = SpyDebugger()
    clock = DefaultServerTimeClock(FakeHttp(), CFG, dbg)
    before = datetime.now(timezone.utc)
    got = clock.now()
    assert before <= got <= datetime.now(timezone.utc)
    assert dbg.warnings == [NOT_SYNCED_WARNING]
    assert "telemetry timestamps and TOTP" in NOT_SYNCED_WARNING


async def test_sync_failure_raises_and_quiet_variant_swallows():
    err = Result.failure(ErrorContext(ErrorKind.NETWORK_UNREACHABLE, "down"))
    clock = DefaultServerTimeClock(FakeHttp(err, err), CFG, NoOpDebugger())
    with pytest.raises(AccelByteError):
        await clock.sync()
    await clock.sync_quietly()
    assert not clock.is_synced()


async def test_http_error_status_raises():
    clock = DefaultServerTimeClock(FakeHttp(Result.success(HttpResponse(503))), CFG, NoOpDebugger())
    with pytest.raises(AccelByteError) as exc:
        await clock.sync()
    assert exc.value.context.kind() == ErrorKind.SERVER_ERROR


async def test_unparseable_body_is_parse_error():
    clock = DefaultServerTimeClock(
        FakeHttp(Result.success(HttpResponse(200, body=b"{}"))), CFG, NoOpDebugger())
    with pytest.raises(AccelByteError) as exc:
        await clock.sync()
    assert exc.value.context.kind() == ErrorKind.PARSE_ERROR


async def test_resync_scheduled_every_hour_and_rescheduled():
    sched = FakeScheduler()
    http = FakeHttp(ok("2026-01-01T00:00:00Z"), ok("2026-01-01T01:00:00Z"))
    clock = DefaultServerTimeClock(http, CFG, NoOpDebugger(), scheduler=sched)
    await clock.sync()
    delay, fn, _ = sched.once[0]
    assert delay == 3600.0
    await fn()
    assert len(http.requests) == 2
    assert len(sched.once) == 2  # sync() re-arms the next resync


async def test_close_cancels_resync():
    sched = FakeScheduler()
    clock = DefaultServerTimeClock(FakeHttp(ok("2026-01-01T00:00:00Z")), CFG, NoOpDebugger(), scheduler=sched)
    await clock.sync()
    clock.close()
    assert sched.once[0][2].cancelled


async def test_noop_clock_is_local_and_never_synced():
    clock = NoOpServerTimeClock()
    assert not clock.is_synced()
    assert clock.last_synced_at() is None
    assert abs((await clock.sync()) - datetime.now(timezone.utc)) < timedelta(seconds=1)
    assert abs(clock.now() - datetime.now(timezone.utc)) < timedelta(seconds=1)
    assert not clock.is_synced()


def test_sdk_default_and_injected_clock():
    sdk = AccelByteSDK(base_url="https://x.io", client_id="c", client_secret="s")
    assert isinstance(sdk.server_time, DefaultServerTimeClock)
    noop = NoOpServerTimeClock()
    sdk2 = AccelByteSDK(base_url="https://x.io", client_id="c", client_secret="s", server_time=noop)
    assert sdk2.server_time is noop


async def test_background_sync_is_fire_and_forget():
    calls = []

    class Clock(NoOpServerTimeClock):
        async def sync(self):
            calls.append(1)
            raise RuntimeError("boom")

    sdk = AccelByteSDK(base_url="https://x.io", client_id="c", client_secret="s", server_time=Clock(),
                       debugger=NoOpDebugger())
    sdk.sync_server_time_in_background()  # must not raise
    import asyncio
    await asyncio.sleep(0.01)
    assert calls == [1]
    await sdk.close()
