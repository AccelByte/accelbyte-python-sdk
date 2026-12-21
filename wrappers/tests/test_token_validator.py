# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""IAM token validator wrapper: providers, lazy login, headers and an end-to-end run on the shared fixtures."""

from __future__ import annotations

import asyncio
import json
import time
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.auth import (
    NamespaceContext,
    Permission,
    ProviderContext,
    TokenValidator,
    TokenValidatorOptions,
    ValidateOptions,
)
from accelbyte_sdk.core.clock import NoOpServerTimeClock
from accelbyte_sdk.core.retry.no_retry import NoRetry
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.wrappers.iam.oauth2 import OAuth2Wrapper
from accelbyte_sdk.wrappers.iam.token_validator import (
    _ApiCaller,
    _NamespaceContextProvider,
    _RevocationProvider,
    MAX_RESPONSE_BYTES,
    _RolePermissionProvider,
    create_iam_token_validator,
)

from .jwt_support import jwk, make_jwt

BASE ="https://demo.accelbyte.io"
FIXTURE = Path(__file__).resolve().parents[2] / "core" / "tests" / "auth" / "testdata" / "token-validation-fixtures.json"

TOKEN_BODY = {
    "access_token": "lazy-at", "token_type": "Bearer", "expires_in": 3600,
    "refresh_expires_in": 0, "namespace": "ns", "user_id": "", "permissions": [], "scope": "commerce",
}
GRANT_PATH = "/iam/v4/oauth/token"
REV_PATH = "/iam/v3/oauth/revocationlist"
JWKS_PATH = "/iam/v3/oauth/jwks"
ROLE_PATH = "/iam/v3/admin/roles/r1"


class FakeHttp:
    """Recording HttpClient: ``routes`` maps a URL path to a body, ``status``/``errors`` per path."""

    def __init__(self, routes: dict | None = None, status: dict | None = None, errors: dict | None = None) -> None:
        self.routes = dict(routes or {})
        self.status = dict(status or {})
        self.errors = dict(errors or {})
        self.seen = []
        self.gate: asyncio.Event | None = None

    async def send(self, request):
        path = urllib.parse.unquote(urllib.parse.urlsplit(request.url).path)
        self.seen.append(request)
        if self.gate is not None and path == GRANT_PATH:
            await self.gate.wait()
        if path in self.errors:
            return Result.failure(ErrorContext(ErrorKind.NETWORK_ERROR, "connection reset", cause=self.errors[path]))
        body = self.routes.get(path, "{}")
        if not isinstance(body, bytes):
            body = body.encode()
        return Result.success(HttpResponse(status_code=self.status.get(path, 200), headers={}, body=body))

    async def aclose(self) -> None:
        return None

    def requests(self, path: str):
        return [r for r in self.seen if urllib.parse.unquote(urllib.parse.urlsplit(r.url).path) == path]

    def last(self, path: str):
        found = self.requests(path)
        return found[-1] if found else None


def header(request, name: str):
    for k, v in request.headers.items():
        if k.lower() == name.lower():
            return v
    return None


@pytest.fixture
async def made():
    created = []

    async def factory(http: FakeHttp, token: str | None = "admin-at", **sdk_kwargs) -> AccelByteSDK:
        sdk = AccelByteSDK(
            base_url=BASE, client_id="cid", client_secret="csec", namespace="ns",
            http_client=http, server_time=NoOpServerTimeClock(), retry=NoRetry(), **sdk_kwargs,
        )
        created.append(sdk)
        if token is not None:
            await sdk.credentials.store_token(TokenData(
                access_token=token, refresh_token=None, expires_in=3600, refresh_expires_in=0,
                user_id="", issued_at=datetime.now(timezone.utc),
            ))
        return sdk

    yield factory
    for s in created:
        await s.close()


def caller(sdk) -> _ApiCaller:
    return _ApiCaller(sdk, OAuth2Wrapper(sdk, jwt_validator=None))


CTX = ProviderContext()


def rev_body(bits, m=None, users=None, k=3, drop_m=False) -> str:
    # bits are rendered by hand so 2^64-1 and 2^53+1 reach the decoder as plain integer literals
    inner = f'"k":{k},"bits":[{",".join(str(b) for b in bits)}]'
    if not drop_m:
        inner = f'"m":{"null" if m is None else m},' + inner
    return '{"revoked_tokens":{' + inner + '},"revoked_users":' + json.dumps(users if users is not None else []) + "}"


# ---- revocation list ----

async def test_revocation_bits_exact_and_basic_auth(made):
    bits = [2**53 + 1, 2**64 - 1, 0]
    http = FakeHttp({REV_PATH: rev_body(bits, m=192)})
    sdk = await made(http, token=None)
    rl = await _RevocationProvider(caller(sdk)).get(CTX)
    assert list(rl.filter.bits) == bits
    assert all(type(b) is int for b in rl.filter.bits)
    assert rl.filter.m == 192 and rl.filter.k == 3
    assert header(http.last(REV_PATH), "Authorization").startswith("Basic ")
    assert http.requests(GRANT_PATH) == []  # basic auth needs no login


async def test_revocation_m_absent_is_none(made):
    http = FakeHttp({REV_PATH: rev_body([1], drop_m=True)})
    rl = await _RevocationProvider(caller(await made(http))).get(CTX)
    assert rl.filter.m is None


@pytest.mark.parametrize("raw,want", [
    ('"2026-12-01T10:00:00Z"', 1796119200),
    ('"2026-12-01T10:00:00.999999Z"', 1796119200),
    ('"2026-12-01T10:00:00.123456789+00:00"', 1796119200),
    ('"2026-12-01T12:00:00+02:00"', 1796119200),
    ("1796119200", 1796119200),
    ("1796119200.9", 1796119200),
    ('"1796119200"', 1796119200),
])
async def test_revoked_at_forms(made, raw, want):
    http = FakeHttp({REV_PATH: '{"revoked_tokens":{"k":1,"bits":[]},"revoked_users":[{"id":"u1","revoked_at":' + raw + "}]}"})
    rl = await _RevocationProvider(caller(await made(http))).get(CTX)
    assert [(u.id, u.revoked_at) for u in rl.revoked_users] == [("u1", want)]


@pytest.mark.parametrize("user", [
    '{"id":"u1"}', '{"id":"u1","revoked_at":null}', '{"id":"u1","revoked_at":"yesterday"}',
    '{"id":"u1","revoked_at":{"a":1}}', '{"id":"u1","revoked_at":true}', '{"id":"u1","revoked_at":""}',
    '{"revoked_at":1}',
])
async def test_revoked_at_errors_raise(made, user):
    http = FakeHttp({REV_PATH: '{"revoked_tokens":{"k":1,"bits":[]},"revoked_users":[' + user + "]}"})
    with pytest.raises(Exception):
        await _RevocationProvider(caller(await made(http))).get(CTX)


@pytest.mark.parametrize("body", [
    '{"revoked_tokens":{"k":1,"bits":[-1]},"revoked_users":[]}',
    '{"revoked_tokens":{"k":1,"bits":[' + str(2**64) + ']},"revoked_users":[]}',
    '{"revoked_tokens":{"k":1,"bits":[1.5]},"revoked_users":[]}',
    '{"revoked_tokens":{"k":"x","bits":[]},"revoked_users":[]}',
    '{"revoked_users":[]}',  # filter absent: malformed, must fail closed rather than reach BloomFilter
    '{"revoked_tokens":null,"revoked_users":[]}',
    "not json", "[]",
])
async def test_revocation_bad_bodies_raise(made, body):
    http = FakeHttp({REV_PATH: body})
    with pytest.raises(Exception):
        await _RevocationProvider(caller(await made(http))).get(CTX)


# ---- roles and namespace context ----

async def test_role_uses_get_role_with_bearer(made):
    http = FakeHttp({ROLE_PATH: '{"roleId":"r1","permissions":[{"resource":"A:{namespace}","action":3},{"resource":"B","action":1}]}'})
    perms = await _RolePermissionProvider(caller(await made(http))).get_role(CTX, "r1")
    assert perms == [Permission("A:{namespace}", 3), Permission("B", 1)]
    assert header(http.last(ROLE_PATH), "Authorization") == "Bearer admin-at"
    assert http.requests(GRANT_PATH) == []


async def test_role_override_provider_path_and_key_case(made):
    path = "/iam/v3/admin/namespaces/my ns/roleoverride/r1/permissions"
    http = FakeHttp({path: '{"permissions":[{"Resource":"X","Action":2},{"resource":"Y","action":4}]}'})
    perms = await _RolePermissionProvider(caller(await made(http))).get_role_override(CTX, "my ns", "r1")
    assert perms == [Permission("X", 2), Permission("Y", 4)]
    assert "my%20ns" in http.last(path).url  # path param is escaped


@pytest.mark.parametrize("body", [
    '{"permissions":[{"resource":"X","action":"2"}]}', '{"permissions":[{"action":2}]}',
    '{"permissions":[{"resource":"X","action":true}]}', "nope", "[]",
])
async def test_role_bad_bodies_raise(made, body):
    http = FakeHttp({ROLE_PATH: body})
    with pytest.raises(Exception):
        await _RolePermissionProvider(caller(await made(http))).get_role(CTX, "r1")


async def test_namespace_context_provider(made):
    path = "/basic/v1/admin/namespaces/game1/context"
    http = FakeHttp({path: '{"namespace":"game1","type":"Game","publisherNamespace":"pub","studioNamespace":"studio"}'})
    nc = await _NamespaceContextProvider(caller(await made(http))).get(CTX, "game1")
    assert nc == NamespaceContext("game1", "Game", "pub", "studio")
    assert header(http.last(path), "Authorization") == "Bearer admin-at"


async def test_namespace_context_missing_fields_are_empty(made):
    http = FakeHttp({"/basic/v1/admin/namespaces/n/context": '{"namespace":"n","type":"Publisher"}'})
    nc = await _NamespaceContextProvider(caller(await made(http))).get(CTX, "n")
    assert (nc.type, nc.publisher_namespace, nc.studio_namespace) == ("Publisher", "", "")


# ---- errors ----

def _calls():
    return {
        REV_PATH: lambda c: _RevocationProvider(c).get(CTX),
        ROLE_PATH: lambda c: _RolePermissionProvider(c).get_role(CTX, "r1"),
        "/iam/v3/admin/namespaces/n/roleoverride/r1/permissions": lambda c: _RolePermissionProvider(c).get_role_override(CTX, "n", "r1"),
        "/basic/v1/admin/namespaces/n/context": lambda c: _NamespaceContextProvider(c).get(CTX, "n"),
    }


@pytest.mark.parametrize("status", [201, 204, 401, 403, 404, 500])
async def test_non_200_raises(made, status):
    for path, call in _calls().items():
        body = '{"revoked_tokens":{"k":1,"bits":[]},"revoked_users":[]}' if path == REV_PATH else '{"permissions":[]}'
        http = FakeHttp({path: body}, status={path: status})
        with pytest.raises(Exception):
            await call(caller(await made(http)))


async def test_transport_error_raises(made):
    for path, call in _calls().items():
        http = FakeHttp(errors={path: OSError("boom")})
        with pytest.raises(Exception):
            await call(caller(await made(http)))


# ---- headers ----

async def test_additional_headers_forwarded_authorization_dropped(made):
    http = FakeHttp({ROLE_PATH: '{"permissions":[]}', REV_PATH: rev_body([0])})
    c = caller(await made(http))
    ctx = ProviderContext({"X-Trace": "t1", "authorization": "Bearer evil", "Authorization": "Bearer evil2"})
    await _RolePermissionProvider(c).get_role(ctx, "r1")
    req = http.last(ROLE_PATH)
    assert header(req, "X-Trace") == "t1"
    assert header(req, "Authorization") == "Bearer admin-at"
    assert sum(1 for k in req.headers if k.lower() == "authorization") == 1
    await _RevocationProvider(c).get(ctx)
    req = http.last(REV_PATH)
    assert header(req, "X-Trace") == "t1"
    assert header(req, "Authorization").startswith("Basic ")


# ---- lazy login ----

async def test_lazy_login_when_no_token(made):
    http = FakeHttp({GRANT_PATH: json.dumps(TOKEN_BODY), ROLE_PATH: '{"permissions":[{"resource":"A","action":1}]}'})
    perms = await _RolePermissionProvider(caller(await made(http, token=None))).get_role(CTX, "r1")
    assert perms == [Permission("A", 1)]
    assert header(http.last(ROLE_PATH), "Authorization") == "Bearer lazy-at"
    login = http.last(GRANT_PATH)
    assert header(login, "Authorization").startswith("Basic ")
    assert b"client_credentials" in login.body


async def test_lazy_login_concurrent_single_grant(made):
    http = FakeHttp({GRANT_PATH: json.dumps(TOKEN_BODY), ROLE_PATH: '{"permissions":[]}'})
    http.gate = asyncio.Event()
    p = _RolePermissionProvider(caller(await made(http, token=None)))
    tasks = [asyncio.create_task(p.get_role(CTX, "r1")) for _ in range(8)]
    for _ in range(30):
        await asyncio.sleep(0)
    http.gate.set()
    await asyncio.gather(*tasks)
    assert len(http.requests(GRANT_PATH)) == 1


async def test_held_token_not_replaced(made):
    http = FakeHttp({ROLE_PATH: '{"permissions":[]}', "/basic/v1/admin/namespaces/n/context": "{}"})
    c = caller(await made(http))
    await _RolePermissionProvider(c).get_role(CTX, "r1")
    await _NamespaceContextProvider(c).get(CTX, "n")
    assert http.requests(GRANT_PATH) == []
    assert header(http.last(ROLE_PATH), "Authorization") == "Bearer admin-at"


async def test_held_expired_token_is_neither_replaced_nor_logged_over(made):
    http = FakeHttp({GRANT_PATH: json.dumps(TOKEN_BODY), ROLE_PATH: '{"permissions":[]}'})
    sdk = await made(http, token=None)
    await sdk.credentials.store_token(TokenData(
        access_token="old-at", refresh_token=None, expires_in=60, refresh_expires_in=0,
        user_id="", issued_at=datetime.now(timezone.utc) - timedelta(hours=2),
    ))
    with pytest.raises(Exception):
        await _RolePermissionProvider(caller(sdk)).get_role(CTX, "r1")
    assert http.requests(GRANT_PATH) == []  # no login over a held token
    assert http.requests(ROLE_PATH) == []  # and no admin call with an unusable token


async def test_provider_requests_bypass_the_http_cache(made):
    http = FakeHttp({ROLE_PATH: '{"permissions":[]}', REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, http_enable_cache=True)
    c = caller(sdk)
    for _ in range(2):
        await _RolePermissionProvider(c).get_role(CTX, "r1")
        await _RevocationProvider(c).get(CTX)
    assert len(http.requests(ROLE_PATH)) == 2
    assert len(http.requests(REV_PATH)) == 2


async def test_response_body_over_cap_is_an_error(made):
    big = b" " * (MAX_RESPONSE_BYTES + 1)
    http = FakeHttp({ROLE_PATH: big})
    with pytest.raises(Exception, match="exceeds"):
        await _RolePermissionProvider(caller(await made(http))).get_role(CTX, "r1")


async def test_lazy_login_failure_is_error_and_no_admin_request(made):
    http = FakeHttp({GRANT_PATH: '{"error":"invalid_client"}', ROLE_PATH: '{"permissions":[]}'}, status={GRANT_PATH: 401})
    with pytest.raises(Exception, match="login failed"):
        await _RolePermissionProvider(caller(await made(http, token=None))).get_role(CTX, "r1")
    assert http.requests(ROLE_PATH) == []


# ---- factory ----

def _access_token(permissions_key: bool = True, value=None) -> str:
    """Signed like an IAM access token; ``permissions`` is present (null by default) unless disabled."""
    now = time.time()
    claims = {"exp": now + 3600, "iat": now, "sub": "user-1", "namespace": "testns", "client_id": "client-0001"}
    if permissions_key:
        claims["permissions"] = value
    return make_jwt(kid="kid-1", claims=claims, now=now)


JWKS_BODY = json.dumps({"keys": [jwk("kid-1")]})


async def test_factory_returns_token_validator_and_forwards_jwks_headers(made):
    http = FakeHttp({JWKS_PATH: JWKS_BODY, REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, token=None)
    v = create_iam_token_validator(sdk)
    assert isinstance(v, TokenValidator)
    r = await v.validate(_access_token(), ValidateOptions(
        namespace="testns", additional_headers={"X-Trace": "jw", "Authorization": "Bearer evil"}))
    assert r.is_ok(), str(r.err)
    for path in (JWKS_PATH, REV_PATH):
        req = http.last(path)
        assert header(req, "X-Trace") == "jw", path
        assert "evil" not in (header(req, "Authorization") or "")
    assert header(http.last(JWKS_PATH), "Authorization") is None


class _SlowJwksHttp(FakeHttp):
    async def send(self, request):
        if urllib.parse.urlsplit(request.url).path == JWKS_PATH:
            await asyncio.sleep(0.01)  # let the concurrent validations interleave inside the fetch
        return await super().send(request)


async def test_concurrent_validations_send_their_own_headers_to_the_jwks_fetch(made):
    token = _access_token()
    http = _SlowJwksHttp({JWKS_PATH: JWKS_BODY, REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, token=None)
    # Two validators (two JWKS caches), so each call performs its own fetch.
    v1, v2 = create_iam_token_validator(sdk), create_iam_token_validator(sdk)
    r1, r2 = await asyncio.gather(
        v1.validate(token, ValidateOptions(namespace="testns", additional_headers={"X-Trace": "one"})),
        v2.validate(token, ValidateOptions(namespace="testns", additional_headers={"X-Trace": "two"})),
    )
    assert r1.is_ok() and r2.is_ok(), (r1.err, r2.err)
    assert sorted(header(r, "X-Trace") for r in http.requests(JWKS_PATH)) == ["one", "two"]


async def test_iam_validator_rejects_token_without_permissions_claim_by_default(made):
    http = FakeHttp({JWKS_PATH: JWKS_BODY, REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, token=None)
    r = await create_iam_token_validator(sdk).validate(_access_token(permissions_key=False))
    assert r.is_err() and r.err.ags_code() == "Unauthenticated"
    assert "no permissions claim" in str(r.err)


async def test_iam_validator_null_permissions_claim_passes(made):
    http = FakeHttp({JWKS_PATH: JWKS_BODY, REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, token=None)
    r = await create_iam_token_validator(sdk).validate(_access_token(permissions_key=True, value=None))
    assert r.is_ok(), str(r.err)


async def test_iam_validator_caller_options_can_turn_the_claim_check_off(made):
    http = FakeHttp({JWKS_PATH: JWKS_BODY, REV_PATH: rev_body([0] * 16, m=1024, k=13)})
    sdk = await made(http, token=None)
    v = create_iam_token_validator(sdk, TokenValidatorOptions(require_permissions_claim=False))
    r = await v.validate(_access_token(permissions_key=False))
    assert r.is_ok(), str(r.err)


# ---- end to end on the shared fixtures ----

CASES = ["valid", "namespace_role_grant", "revoked_token", "revoked_user", "no_permission", "wildcard_grant"]


def _perms_json(perms) -> str:
    return json.dumps({"permissions": [{"resource": p["resource"], "action": p["action"]} for p in perms]})


async def test_end_to_end_shared_fixtures(made):
    fx = json.loads(FIXTURE.read_text(encoding="utf-8"))
    ran = []
    for tk in fx["tokens"]:
        if tk["name"] not in CASES:
            continue
        ran.append(tk["name"])
        rl = tk["revocationList"]
        users = [
            {"id": u["id"], "revoked_at": datetime.fromtimestamp(u["revokedAt"], timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            for u in rl["revokedUsers"]
        ]
        b = rl["bloom"]
        body = {"revoked_tokens": {"k": b["k"], "bits": b["bits"]}, "revoked_users": users}
        if b.get("m") is not None:
            body["revoked_tokens"]["m"] = b["m"]
        routes = {JWKS_PATH: json.dumps(fx["jwks"]), REV_PATH: json.dumps(body), GRANT_PATH: json.dumps(TOKEN_BODY)}
        for r in tk["rolePermissions"]:
            if r["kind"] == "role":
                routes[f"/iam/v3/admin/roles/{r['roleId']}"] = _perms_json(r["permissions"])
            else:
                routes[f"/iam/v3/admin/namespaces/{r['namespace']}/roleoverride/{r['roleId']}/permissions"] = _perms_json(r["permissions"])
        for nc in tk["namespaceContexts"]:
            routes[f"/basic/v1/admin/namespaces/{nc['namespace']}/context"] = json.dumps(nc)
        http = FakeHttp(routes)
        sdk = await made(http, token=None)  # no token held: lazy login
        vo = tk["validatorOptions"]
        v = create_iam_token_validator(
            sdk,
            TokenValidatorOptions(expected_issuer=vo["expectedIssuer"] or "", expected_audience=vo["expectedAudience"] or "",
                                  require_permissions_claim=vo.get("requirePermissionsClaim", False)),
            oauth2=OAuth2Wrapper(sdk, jwt_validator=None),
        )
        o = tk["options"]
        p = o["permission"]
        result = await v.validate(tk["jwt"], ValidateOptions(
            permission=Permission(p["resource"], p["action"]) if p else None,
            namespace=o["namespace"] or "", user_id=o["userId"] or "",
            additional_headers={"X-Trace": "e2e"},
        ))
        got = "Ok" if result.is_ok() else result.err.ags_code()
        assert got == tk["expected"], (tk["name"], result.err)
        for path in (JWKS_PATH, REV_PATH):
            assert header(http.last(path), "X-Trace") == "e2e", (tk["name"], path)
    assert sorted(ran) == sorted(CASES)
