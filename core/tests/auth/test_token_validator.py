# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import time
from datetime import datetime, timezone

import pytest

from accelbyte_sdk.core.auth.claims import Claims
from accelbyte_sdk.core.auth.jwt_validator import JwksCache, JwtValidator
from accelbyte_sdk.core.auth.permission import Permission
from accelbyte_sdk.core.auth.providers import BloomParams, Providers, RevocationList
from accelbyte_sdk.core.auth.token_validator import (
    FailurePolicy,
    Outcome,
    TokenValidator,
    TokenValidatorOptions,
    ValidateOptions,
)
from accelbyte_sdk.core.types.result import Result

from . import fixtures_support as fx
from .jwt_support import jwk, make_jwt

FX = fx.load()


def validate_opts(tok: dict) -> ValidateOptions:
    o = tok["options"]
    p = o["permission"]
    return ValidateOptions(
        permission=Permission(p["resource"], p["action"]) if p else None,
        namespace=o["namespace"] or "",
        user_id=o["userId"] or "",
    )


def outcome_of(result) -> str:
    return "Ok" if result.is_ok() else result.err.ags_code()


class Clock:
    def __init__(self, t: float) -> None:
        self.t = t

    def __call__(self) -> float:
        return self.t


@pytest.mark.parametrize("tok", FX["tokens"], ids=lambda t: t["name"])
async def test_token_outcomes(tok):
    env = fx.FakeEnv(tok)
    vo = tok["validatorOptions"]
    o = TokenValidatorOptions(expected_issuer=vo["expectedIssuer"] or "", expected_audience=vo["expectedAudience"] or "",
                              require_permissions_claim=vo.get("requirePermissionsClaim", False))
    v = TokenValidator(fx.new_jwt(), env.providers(), o)
    result = await v.validate(tok["jwt"], validate_opts(tok))
    assert outcome_of(result) == tok["expected"], result.err
    if tok["expected"] == "Ok":
        assert isinstance(result.ok, Claims)
    else:
        assert result.ok is None
        assert result.err.ags_code() in {o.value for o in Outcome}


@pytest.mark.parametrize("fc", FX["failureCases"], ids=lambda c: c["name"])
async def test_failure_matrix(fc):
    base = datetime(2026, 12, 9, tzinfo=timezone.utc).timestamp()
    clock = Clock(base)
    toks = {t["name"]: t for t in FX["tokens"]}
    env = fx.FakeEnv(toks[fc["steps"][0]["token"]])
    c = fc["config"]
    o = TokenValidatorOptions(
        revocation_ttl=c["revocationTtlSeconds"],
        role_permission_ttl=c["rolePermissionTtlSeconds"],
        namespace_context_ttl=c["namespaceContextTtlSeconds"],
        stale_grace=c["staleGraceSeconds"],
        failure_policy=FailurePolicy.FAIL_OPEN if c["failurePolicy"] == "FailOpen" else FailurePolicy.FAIL_CLOSED,
        now=clock,
    )
    v = TokenValidator(fx.new_jwt(), env.providers(), o)
    for i, st in enumerate(fc["steps"]):
        tok = toks[st["token"]]
        env.set(tok, st["providers"])
        clock.t = base + st["atSeconds"]
        result = await v.validate(tok["jwt"], validate_opts(tok))
        assert outcome_of(result) == st["expected"], f"step {i}: {result.err}"
        cc = st["cumulativeCallCounts"]
        if cc:
            assert (env.rev_calls, env.role_calls, env.ctx_calls) == (
                cc["revocation"], cc["role"], cc["namespaceContext"]), f"step {i}"


async def test_clock_may_return_datetime():
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions(now=lambda: datetime.now(timezone.utc)))
    assert (await v.validate(tok["jwt"], validate_opts(tok))).is_ok()
    assert (await v.validate(tok["jwt"], validate_opts(tok))).is_ok()
    assert env.rev_calls == 1


async def spin_until(pred, limit=10_000):
    """Yield to the loop until pred() (bounded by iterations, not wall time)."""
    for _ in range(limit):
        if pred():
            return
        await asyncio.sleep(0)
    raise AssertionError("condition never reached")


async def test_single_flight_under_concurrency():
    tok = fx.token("role_claim_grant")
    env = fx.FakeEnv(tok)
    env.gate = asyncio.Event()
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions())
    n = 50
    tasks = [asyncio.ensure_future(v.validate(tok["jwt"], validate_opts(tok))) for _ in range(n)]
    # Release the provider only once every caller waits on the one shared revocation fetch.
    await spin_until(lambda: v._revocation.joined >= n)
    await spin_until(lambda: env.rev_calls >= 1)
    assert env.rev_calls == 1
    env.gate.set()
    results = await asyncio.wait_for(asyncio.gather(*tasks), 10)
    assert all(r.is_ok() for r in results), [r.err for r in results if r.is_err()]
    assert (env.rev_calls, env.role_calls, env.ctx_calls) == (1, 1, 1)


async def test_cancelled_waiter_does_not_break_shared_fetch():
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)
    env.gate = asyncio.Event()
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions())
    a = asyncio.ensure_future(v.validate(tok["jwt"], validate_opts(tok)))
    b = asyncio.ensure_future(v.validate(tok["jwt"], validate_opts(tok)))
    await spin_until(lambda: v._revocation.joined >= 2)
    a.cancel()
    await spin_until(lambda: a.cancelled())
    env.gate.set()
    assert (await asyncio.wait_for(b, 10)).is_ok()
    assert env.rev_calls == 1


async def test_no_empty_role_caching():
    tok = fx.token("role_claim_grant")
    clock = Clock(datetime(2026, 12, 9, tzinfo=timezone.utc).timestamp())
    env = fx.FakeEnv(tok)
    v = TokenValidator(
        fx.new_jwt(), env.providers(), TokenValidatorOptions(failure_policy=FailurePolicy.FAIL_OPEN, now=clock))
    # A failing provider is never stored as an empty role.
    env.set(tok, {"revocation": "ok", "role": "error", "namespaceContext": "ok"})
    assert outcome_of(await v.validate(tok["jwt"], validate_opts(tok))) == "InsufficientPermissions"
    env.set(tok, {"revocation": "ok", "role": "ok", "namespaceContext": "ok"})
    assert (await v.validate(tok["jwt"], validate_opts(tok))).is_ok()
    assert env.role_calls == 2

    # A successful empty answer lives for the TTL only.
    env2 = fx.FakeEnv(tok)
    env2.role_override = lambda: []
    v2 = TokenValidator(fx.new_jwt(), env2.providers(), TokenValidatorOptions(now=clock))
    assert outcome_of(await v2.validate(tok["jwt"], validate_opts(tok))) == "InsufficientPermissions"
    env2.role_override = None
    clock.t += 2 * 3600
    assert (await v2.validate(tok["jwt"], validate_opts(tok))).is_ok()


async def test_additional_headers_reach_providers():
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions())
    o = validate_opts(tok)
    o.additional_headers = {"traceparent": "00-abc"}
    assert (await v.validate(tok["jwt"], o)).is_ok()
    assert env.last_headers == {"traceparent": "00-abc"}


async def test_validate_claims_matches_validate():
    j = fx.new_jwt()
    for name in ["valid", "expired", "bad_signature", "wildcard_grant"]:
        tok = fx.token(name)["jwt"]
        r1, r2 = await j.validate(tok), await j.validate_claims(tok)
        assert r1.is_ok() == r2.is_ok(), name
        if r1.is_ok():
            assert (r1.ok["sub"], r1.ok["namespace"], r1.ok["exp"]) == (
                r2.ok.subject, r2.ok.namespace, r2.ok.expires_at)
        else:
            assert r1.err.ags_code() == r2.err.ags_code()


@pytest.mark.parametrize("bad", ["", "a.b", "a.b.c.d", "...", "x.y.z", None, 42, b"a.b.c"])
async def test_validate_never_raises_on_malformed_input(bad):
    env = fx.FakeEnv(fx.token("valid"))
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions())
    result = await v.validate(bad, ValidateOptions())
    assert outcome_of(result) == "Unauthenticated"
    assert env.rev_calls == 0


@pytest.mark.parametrize("ignore_cancel", [False, True], ids=["respects_cancel", "ignores_cancel"])
async def test_hung_provider_times_out_and_recovers(ignore_cancel):
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)
    calls = 0
    release = asyncio.Event()

    class Hung:
        async def get(self, ctx):
            nonlocal calls
            calls += 1
            if calls == 1:
                while True:
                    try:
                        await release.wait()
                        raise RuntimeError("hung provider gave up")
                    except asyncio.CancelledError:
                        if not ignore_cancel:
                            raise
                        await asyncio.sleep(3600)  # swallows the cancel and keeps hanging
            return await env.get(ctx)

    p = env.providers()
    p = Providers(revocation=Hung(), roles=p.roles, namespace_contexts=p.namespace_contexts)
    v = TokenValidator(fx.new_jwt(), p, TokenValidatorOptions(fetch_timeout=0.05))
    start = time.monotonic()
    assert outcome_of(await v.validate(tok["jwt"], validate_opts(tok))) == "Unavailable"
    assert time.monotonic() - start < 5
    # The slot was cleared: a later call reaches the now working provider.
    assert (await v.validate(tok["jwt"], validate_opts(tok))).is_ok()
    assert calls == 2
    release.set()


async def test_provider_returning_nothing_or_missing_is_unavailable():
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)

    class Nil:
        async def get(self, ctx):
            return None

    p = env.providers()
    v = TokenValidator(fx.new_jwt(), Providers(revocation=Nil(), roles=p.roles, namespace_contexts=p.namespace_contexts))
    assert outcome_of(await v.validate(tok["jwt"], validate_opts(tok))) == "Unavailable"
    v = TokenValidator(fx.new_jwt(), Providers())
    assert outcome_of(await v.validate(tok["jwt"], validate_opts(tok))) == "Unavailable"


async def test_validator_without_jwt_validator_is_unauthenticated():
    v = TokenValidator(None, Providers())
    assert outcome_of(await v.validate("x.y.z", ValidateOptions())) == "Unauthenticated"


@pytest.mark.parametrize("case", FX["bloomInvalid"], ids=lambda c: c["name"])
async def test_invalid_bloom_parameters_make_the_validator_unavailable(case):
    tok = dict(fx.token("valid"))
    rl = dict(tok["revocationList"])
    bloom = {"k": case["k"], "bits": list(case["bits"])}
    if case.get("m") is not None:
        bloom["m"] = case["m"]
    rl["bloom"] = bloom
    tok["revocationList"] = rl
    v = TokenValidator(fx.new_jwt(), fx.FakeEnv(tok).providers(), TokenValidatorOptions())
    r = await v.validate(tok["jwt"], validate_opts(tok))
    assert outcome_of(r) == "Unavailable"


async def test_raising_clock_does_not_hang_callers_or_leave_the_slot_stuck():
    tok = fx.token("valid")
    env = fx.FakeEnv(tok)

    def boom():
        raise RuntimeError("clock broke")

    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions(now=boom))
    for _ in range(2):  # the second call proves the in-flight slot was released
        r = await asyncio.wait_for(v.validate(tok["jwt"], validate_opts(tok)), 5)
        assert outcome_of(r) == "Unavailable"
    assert v._revocation.inflight is None


async def test_unexpected_exception_after_jwt_is_unavailable_not_raised():
    tok = fx.token("role_claim_grant")
    env = fx.FakeEnv(tok)
    env.role_override = lambda: ["not-a-permission"]  # provider data of the wrong type
    v = TokenValidator(fx.new_jwt(), env.providers(), TokenValidatorOptions())
    r = await v.validate(tok["jwt"], validate_opts(tok))
    assert outcome_of(r) == "Unavailable"


def _signature_spellings(jwt: str) -> list[str]:
    """Other textual spellings of the same signature bytes (only the spare bits of the last char differ)."""
    import base64

    head, sig = jwt.rsplit(".", 1)
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    out = []
    for ch in alphabet:
        cand = sig[:-1] + ch
        if cand != sig and base64.urlsafe_b64decode(cand + "=" * (-len(cand) % 4)) == base64.urlsafe_b64decode(
            sig + "=" * (-len(sig) % 4)
        ):
            out.append(f"{head}.{cand}")
    out.append(f"{head}.{sig}=")  # padded
    return out


async def test_non_canonical_signature_spellings_are_unauthenticated():
    tok = next(t for t in FX["tokens"] if t["expected"] == "Ok")
    spellings = _signature_spellings(tok["jwt"])
    assert len(spellings) >= 2, "token signature has no spare bits to re-spell"
    vo = tok["validatorOptions"]
    o = TokenValidatorOptions(expected_issuer=vo["expectedIssuer"] or "", expected_audience=vo["expectedAudience"] or "",
                              require_permissions_claim=vo.get("requirePermissionsClaim", False))

    async def run(jwt: str):
        env = fx.FakeEnv(tok)
        v = TokenValidator(fx.new_jwt(), env.providers(), o)
        return await v.validate(jwt, validate_opts(tok))

    assert outcome_of(await run(tok["jwt"])) == "Ok"
    for s in spellings:
        r = await run(s)
        assert outcome_of(r) == "Unauthenticated", s
        assert s not in str(r.err)


def _jwks_validator() -> JwtValidator:
    async def fetch():
        return Result.success([jwk("kid-1")])

    return JwtValidator(JwksCache(fetch))


class _NoRevocations:
    async def get(self, ctx):
        return RevocationList(filter=BloomParams(k=1, bits=[0]))


def _signed(permissions_key: bool, value=None) -> str:
    now = time.time()
    claims = {"exp": now + 3600, "iat": now, "sub": "user-1", "namespace": "ns"}
    if permissions_key:
        claims["permissions"] = value
    return make_jwt(claims=claims, now=now)


@pytest.mark.parametrize("require", [True, False])
async def test_missing_permissions_claim_is_unauthenticated_only_when_required(require):
    v = TokenValidator(_jwks_validator(), Providers(revocation=_NoRevocations()),
                       TokenValidatorOptions(require_permissions_claim=require))
    r = await v.validate(_signed(permissions_key=False))
    if require:
        assert outcome_of(r) == "Unauthenticated"
        assert "no permissions claim" in str(r.err)
    else:
        assert outcome_of(r) == "Ok"


async def test_null_permissions_claim_passes_when_required():
    v = TokenValidator(_jwks_validator(), Providers(revocation=_NoRevocations()),
                       TokenValidatorOptions(require_permissions_claim=True))
    r = await v.validate(_signed(permissions_key=True, value=None))
    assert outcome_of(r) == "Ok"
    assert r.ok.has_permissions_claim is True
    assert r.ok.permissions == []
