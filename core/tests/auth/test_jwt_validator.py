# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import json
import time
import pytest
from accelbyte_sdk.core.auth.jwt_validator import JwksCache, JwtFailure, JwtValidator
from accelbyte_sdk.core.types import ErrorContext, ErrorKind, Result

from .jwt_support import b64, jwk, make_jwt


class Fetcher:
    def __init__(self, *key_sets):
        self.key_sets = list(key_sets)
        self.calls = 0

    async def __call__(self):
        self.calls += 1
        await asyncio.sleep(0)
        idx = min(self.calls, len(self.key_sets)) - 1
        return Result.success(self.key_sets[idx])


def validator(*key_sets, clock=time.time):
    fetcher = Fetcher(*key_sets)
    return JwtValidator(JwksCache(fetcher), clock=clock), fetcher


def failure(result) -> str:
    assert result.is_err()
    return result.err.ags_code()


async def test_valid_token_returns_claims():
    v, _ = validator([jwk("kid-1")])
    result = await v.validate(make_jwt())
    assert result.is_ok()
    assert result.ok["sub"] == "user-1"


@pytest.mark.parametrize("token", ["", "a.b", "a.b.c.d", ".b.c"])
async def test_step1_format(token):
    v, fetcher = validator([jwk("kid-1")])
    assert failure(await v.validate(token)) == JwtFailure.MALFORMED_JWT
    assert fetcher.calls == 0


async def test_step2_bad_header():
    v, _ = validator([jwk("kid-1")])
    token = f"{b64(b'not json')}.{b64(b'{}')}.sig"
    assert failure(await v.validate(token)) == JwtFailure.MALFORMED_JWT


async def test_step3_alg_checked_before_signature_and_jwks():
    v, fetcher = validator([jwk("kid-1")])
    token = make_jwt(header={"alg": "HS256", "kid": "kid-1"})
    assert failure(await v.validate(token)) == JwtFailure.ALGORITHM_MISMATCH
    assert fetcher.calls == 0  # never reached RSA / JWKS work


async def test_step4_missing_kid():
    v, _ = validator([jwk("kid-1")])
    token = make_jwt(header={"alg": "RS256"})
    assert failure(await v.validate(token)) == JwtFailure.MALFORMED_JWT


async def test_step5_signature_mismatch():
    v, _ = validator([jwk("kid-1")])
    token = make_jwt(kid="kid-1", sign_with="kid-2")
    assert failure(await v.validate(token)) == JwtFailure.SIGNATURE_MISMATCH


async def test_step5_tampered_payload_rejected():
    v, _ = validator([jwk("kid-1")])
    head, _payload, sig = make_jwt().split(".")
    forged = b64(json.dumps({"exp": time.time() + 9999, "sub": "admin"}).encode())
    assert failure(await v.validate(f"{head}.{forged}.{sig}")) == JwtFailure.SIGNATURE_MISMATCH


async def test_signature_check_precedes_expiry_check():
    v, _ = validator([jwk("kid-1")])
    token = make_jwt(claims={"exp": 1}, sign_with="kid-2")
    assert failure(await v.validate(token)) == JwtFailure.SIGNATURE_MISMATCH


async def test_step7_missing_exp():
    v, _ = validator([jwk("kid-1")])
    result = await v.validate(make_jwt(claims={"sub": "u"}))
    assert failure(result) == JwtFailure.MALFORMED_JWT
    assert "Missing exp claim" in result.err.message()


async def test_step8_expired():
    v, _ = validator([jwk("kid-1")])
    assert failure(await v.validate(make_jwt(claims={"exp": time.time() - 1}))) == JwtFailure.TOKEN_EXPIRED


async def test_step9_clock_skew():
    v, _ = validator([jwk("kid-1")])
    now = time.time()
    ok = await v.validate(make_jwt(claims={"exp": now + 100, "iat": now + 5}))
    assert ok.is_ok()
    bad = await v.validate(make_jwt(claims={"exp": now + 100, "iat": now + 60}))
    assert failure(bad) == JwtFailure.CLOCK_SKEW_VIOLATION


async def test_iat_absent_is_skipped():
    v, _ = validator([jwk("kid-1")])
    assert (await v.validate(make_jwt(claims={"exp": time.time() + 100}))).is_ok()


async def test_kid_miss_refetches_once_then_succeeds():
    v, fetcher = validator([jwk("kid-1")], [jwk("kid-1"), jwk("kid-2")])
    assert (await v.validate(make_jwt("kid-1"))).is_ok()
    assert fetcher.calls == 1
    assert (await v.validate(make_jwt("kid-2"))).is_ok()
    assert fetcher.calls == 2


async def test_kid_still_missing_after_refetch_is_rejected():
    v, fetcher = validator([jwk("kid-1")])
    assert failure(await v.validate(make_jwt("kid-2"))) == JwtFailure.SIGNATURE_MISMATCH
    assert fetcher.calls == 2


async def test_key_selection_filter_ignores_alg_but_needs_use_sig_and_kid():
    v, _ = validator([jwk("kid-1", alg="RS512")])  # alg is not a filter
    assert (await v.validate(make_jwt())).is_ok()
    for field, value in (("use", "enc"), ("kty", "EC"), ("kid", None)):
        entry = jwk("kid-1")
        if value is None:
            del entry[field]
        else:
            entry[field] = value
        v2, _ = validator([entry])
        assert (await v2.validate(make_jwt())).is_err()


async def test_concurrent_first_logins_share_one_fetch():
    v, fetcher = validator([jwk("kid-1")])
    results = await asyncio.gather(*(v.validate(make_jwt()) for _ in range(5)))
    assert all(r.is_ok() for r in results)
    assert fetcher.calls == 1


async def test_jwks_cache_has_no_ttl():
    v, fetcher = validator([jwk("kid-1")])
    for _ in range(3):
        await v.validate(make_jwt())
    assert fetcher.calls == 1


async def test_fetch_failure_is_propagated_and_not_cached():
    calls = []

    async def fetch():
        calls.append(1)
        if len(calls) == 1:
            return Result.failure(ErrorContext(ErrorKind.NETWORK_UNREACHABLE, "down"))
        return Result.success([jwk("kid-1")])

    v = JwtValidator(JwksCache(fetch))
    first = await v.validate(make_jwt())
    assert first.is_err() and first.err.kind() == ErrorKind.NETWORK_UNREACHABLE
    assert (await v.validate(make_jwt())).is_ok()


# ---- forged kid hardening (the kid is read before the signature is verified) ----

class _Clock:
    def __init__(self) -> None:
        self.t = 1000.0

    def __call__(self) -> float:
        return self.t


def _hardened(*key_sets):
    fetcher, clock = Fetcher(*key_sets), _Clock()
    return JwtValidator(JwksCache(fetcher, clock=clock)), fetcher, clock


async def test_unknown_kid_flood_makes_at_most_two_fetches():
    v, f, _ = _hardened([jwk("kid-1")])
    for i in range(100):
        r = await v.validate(make_jwt(kid=f"fake-{i}", sign_with="kid-1"))
        assert r.is_err()
    assert f.calls <= 2


async def test_over_long_kid_is_rejected_without_fetch():
    v, f, _ = _hardened([jwk("kid-1")])
    r = await v.validate(make_jwt(kid="k" * 257, sign_with="kid-1"))
    assert failure(r) == "MalformedJwt"
    assert f.calls == 0
    cache = JwksCache(f)
    assert (await cache.get("k" * 257)).ok is None and f.calls == 0


async def test_rotated_kid_resolves_after_the_miss_interval():
    v, f, clock = _hardened([jwk("kid-1")], [jwk("kid-1")], [jwk("kid-1"), jwk("kid-2")])
    assert (await v.validate(make_jwt("kid-1"))).is_ok()
    assert f.calls == 1
    assert (await v.validate(make_jwt("kid-2"))).is_err()  # first miss: one refetch, key not there yet
    assert f.calls == 2
    assert (await v.validate(make_jwt("kid-2"))).is_err()  # inside the interval: no fetch
    assert f.calls == 2
    clock.t += 31
    assert (await v.validate(make_jwt("kid-2"))).is_ok()
    assert f.calls == 3


async def test_concurrent_misses_wait_for_the_single_refetch():
    f = Fetcher([jwk("kid-1")], [jwk("kid-1"), jwk("kid-2")])
    cache = JwksCache(f, clock=_Clock())
    await cache.get("kid-1")

    async def lookup():
        r = await cache.get("kid-2")
        if r.ok is None:
            assert (await cache.refresh_on_miss()).is_ok()
            r = await cache.get("kid-2")
        return r.ok is not None

    assert await asyncio.gather(*(lookup() for _ in range(5))) == [True] * 5
    assert f.calls == 2  # cold load + exactly one refetch


async def test_failed_refetch_does_not_consume_the_miss_window():
    state = {"calls": 0}

    async def fetch():
        state["calls"] += 1
        if state["calls"] == 2:
            return Result.failure(ErrorContext(ErrorKind.SERVER_ERROR, "outage"))
        return Result.success([jwk("kid-1"), jwk("kid-2")] if state["calls"] > 2 else [jwk("kid-1")])

    v = JwtValidator(JwksCache(fetch, clock=_Clock()))
    assert (await v.validate(make_jwt("kid-1"))).is_ok()
    assert (await v.validate(make_jwt("kid-2"))).is_err()  # refetch fails
    assert (await v.validate(make_jwt("kid-2"))).is_ok()  # window not consumed: retry succeeds
    assert state["calls"] == 3


async def test_cancelled_leader_does_not_stick_the_inflight_slot():
    clock = _Clock()
    gate = asyncio.Event()
    state = {"calls": 0}

    async def fetch():
        state["calls"] += 1
        if state["calls"] == 2:
            await gate.wait()
        return Result.success([jwk("kid-1"), jwk("kid-2")] if state["calls"] >= 2 else [jwk("kid-1")])

    cache = JwksCache(fetch, clock=clock)
    await cache.get("kid-1")
    leader = asyncio.ensure_future(cache.refresh_on_miss())
    await asyncio.sleep(0)
    waiters = [asyncio.ensure_future(cache.refresh_on_miss()) for _ in range(3)]
    await asyncio.sleep(0)
    leader.cancel()
    await asyncio.sleep(0)
    gate.set()
    assert all(r.is_ok() for r in await asyncio.gather(*waiters))
    assert (await cache.get("kid-2")).ok is not None
    assert state["calls"] == 2
    assert cache._inflight is None
    clock.t += 31
    assert (await cache.refresh_on_miss()).is_ok()
    assert state["calls"] == 3  # slot not stuck: a later miss refetches
