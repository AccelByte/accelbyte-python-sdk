# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Token validator wired to the AGS IAM and Basic services.

``create_iam_token_validator(sdk)`` returns a core ``TokenValidator`` whose JWKS, revocation
list, role permissions and namespace context come from the services behind ``sdk``.

* JWKS and the revocation list use the client credentials of ``sdk`` (Basic auth, no token).
* Role and namespace-context lookups are admin calls and need a bearer token. When ``sdk``
  holds no token at all, the first such call logs in once with ``OAuth2Wrapper.login_client``
  (client credentials; the wrapper serialises concurrent logins into one grant) and proceeds. A
  failed login raises, so the validator reports ``Unavailable`` (or ``InsufficientPermissions``
  under ``FAIL_OPEN``); no admin request is sent. A token the SDK already holds is used as is,
  even if expired and not refreshable: the validator never logs in over it nor replaces it, the
  admin call fails and the validator reports ``Unavailable``. The client needs the permissions ``ADMIN:ROLE [READ]`` and ``ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]``.
* ``ValidateOptions.additional_headers`` are sent on every call, JWKS included, except
  ``Authorization``, which is never overridden.

The calls go through ``sdk.raw()`` (the SDK's HTTP pipeline: retry, hooks, debugger) instead of
the generated operations because those cannot carry per-request headers and the revocation list
needs exact unsigned 64-bit integers (taken from the JSON text, never through a float) and a
``revoked_at`` that may be an RFC 3339 string or a number. Providers raise on any failure; they
never return an empty success.
"""

from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from contextvars import ContextVar
from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.auth import (
    BloomParams,
    JwksCache,
    JwtValidator,
    NamespaceContext,
    Permission,
    ProviderContext,
    Providers,
    RevocationList,
    RevokedUser,
    TokenValidator,
    TokenValidatorOptions,
    ValidateOptions,
)
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, ResponseInfo
from accelbyte_sdk.core.types.result import AccelByteError, Result
from accelbyte_sdk.services.basic.models import NamespaceContext as _BasicNamespaceContext

from .oauth2 import OAuth2Wrapper

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK

_U64_MAX = 2**64 - 1

# A provider response body larger than this is an error (the whole body is JSON-parsed).
MAX_RESPONSE_BYTES = 16 * 1024 * 1024

# Headers of the validation in progress, read by the JWKS fetch (the core JwksCache takes no arguments).
_current_headers: ContextVar[Mapping[str, str] | None] = ContextVar("iam_token_validator_headers", default=None)


def create_iam_token_validator(
    sdk: AccelByteSDK,
    options: TokenValidatorOptions | None = None,
    *,
    oauth2: OAuth2Wrapper | None = None,
) -> TokenValidator:
    """Build a ``TokenValidator`` over the IAM and Basic services behind ``sdk``.

    ``oauth2`` is the wrapper used for the lazy client-credentials login (default: a new
    ``OAuth2Wrapper(sdk)`` owned by this validator). Pass your own to share its login state
    or to configure it.

    ``options`` defaults to ``TokenValidatorOptions(require_permissions_claim=True)``: IAM omits the
    ``permissions`` claim on refresh and ID tokens, so they are rejected. A supplied ``options`` is
    used as is; its ``require_permissions_claim`` (default False) decides the check.
    """
    if sdk is None:
        raise ValueError("create_iam_token_validator: sdk must not be None")
    if options is None:
        options = TokenValidatorOptions(require_permissions_claim=True)
    api = _ApiCaller(sdk, oauth2 if oauth2 is not None else OAuth2Wrapper(sdk))
    jwt = JwtValidator(JwksCache.for_sdk(sdk, headers=_current_headers.get))
    providers = Providers(
        revocation=_RevocationProvider(api),
        roles=_RolePermissionProvider(api),
        namespace_contexts=_NamespaceContextProvider(api),
    )
    return _IamTokenValidator(jwt, providers, options, sdk.debugger)


class _IamTokenValidator(TokenValidator):
    """``TokenValidator`` that makes the validation's additional headers visible to the JWKS fetch."""

    async def validate(self, token: str, options: ValidateOptions | None = None):  # type: ignore[override]
        reset = _current_headers.set(options.additional_headers if options is not None else None)
        try:
            return await super().validate(token, options)
        finally:
            _current_headers.reset(reset)


def _fail(message: str, status: int | None = None, cause: BaseException | None = None) -> AccelByteError:
    return AccelByteError(ErrorContext(
        ErrorKind.SERVER_ERROR if status is not None and status >= 500 else ErrorKind.CLIENT_ERROR,
        message,
        response=ResponseInfo(status_code=status) if status is not None else None,
        cause=cause,
    ))


class _ApiCaller:
    """Sends the validator's GET requests."""

    def __init__(self, sdk: AccelByteSDK, oauth2: OAuth2Wrapper) -> None:
        self._sdk = sdk
        self._oauth2 = oauth2

    @staticmethod
    def _forward(ctx: ProviderContext) -> dict[str, str]:
        """Additional headers of ``ctx``, never ``Authorization``."""
        return {k: v for k, v in (ctx.additional_headers or {}).items() if k.lower() != "authorization"}

    async def _ensure_token(self) -> None:
        """Log in with client credentials only when no token is stored at all; a stored token
        (even expired) is never replaced: the request then fails through the credential path."""
        creds = self._sdk.credentials
        has_token = getattr(creds, "has_token", None)
        if has_token is not None:
            if has_token():
                return
        elif (await creds.get_valid_token()).is_ok():
            return
        login = await self._oauth2.login_client()
        if login.is_err():
            raise _fail(f"token validator: admin token login failed: {login.err}", cause=AccelByteError(login.err))  # type: ignore[arg-type]
        after = await self._sdk.credentials.get_valid_token()
        if after.is_err():
            raise _fail(f"token validator: admin token unavailable after login: {after.err}")

    async def get_json(
        self, ctx: ProviderContext, path: str, *, bearer: bool, path_params: Mapping[str, str] | None = None
    ) -> Any:
        """GET ``path``; the 200 body parsed from JSON text. Any other outcome raises."""
        if bearer:
            await self._ensure_token()
        # without_cache: revocation list, roles and namespace context must never be served stale.
        request = self._sdk.raw().get(self._sdk.config.base_url().rstrip("/") + path).without_cache()
        for name, value in (path_params or {}).items():
            request = request.with_path_param(name, value)
        request = request.with_header("Accept", "application/json")
        for name, value in self._forward(ctx).items():
            request = request.with_header(name, value)
        request = request.with_bearer_token() if bearer else request.with_basic_auth()
        result = await request.execute()
        if result.is_err():
            raise AccelByteError(result.err)  # type: ignore[arg-type]
        response = result.ok
        assert response is not None
        if response.status_code != 200:
            raise _fail(f"token validator: GET {path} returned HTTP {response.status_code}", response.status_code)
        if len(response.body or b"") > MAX_RESPONSE_BYTES:
            raise _fail(f"token validator: GET {path}: response body exceeds {MAX_RESPONSE_BYTES} bytes")
        try:
            return json.loads(response.body)
        except (ValueError, TypeError) as e:
            raise _fail(f"token validator: GET {path}: response is not JSON: {e}", cause=e) from e


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _key(d: Mapping[str, Any], name: str) -> Any:
    """Exact key, then case-insensitive (the BE answers camelCase and PascalCase in places)."""
    if name in d:
        return d[name]
    lowered = name.lower()
    for k, v in d.items():
        if isinstance(k, str) and k.lower() == lowered:
            return v
    return None


# ---- revocation list ----

_RFC3339 = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})[Tt ](\d{2}):(\d{2}):(\d{2})(?:\.(\d+))?([Zz]|[+-]\d{2}:?\d{2})$"
)


def _parse_revoked_at(raw: Any) -> int:
    """Epoch seconds (floored) from a JSON number, a numeric string or an RFC 3339 string."""
    if raw is None:
        raise ValueError("missing revoked_at")
    if isinstance(raw, bool) or not isinstance(raw, (int, float, str)):
        raise ValueError(f"bad revoked_at {raw!r}")
    if isinstance(raw, str):
        text = raw.strip()
        if not text:
            raise ValueError("empty revoked_at")
        match = _RFC3339.match(text)
        if match is None:
            try:
                raw = float(text) if not re.fullmatch(r"-?\d+", text) else int(text)
            except ValueError:
                raise ValueError(f"bad revoked_at {text!r}") from None
        else:
            year, month, day, hour, minute, second, _frac, zone = match.groups()
            if zone in ("Z", "z"):
                offset = timedelta(0)
            else:
                digits = zone[1:].replace(":", "")
                offset = timedelta(hours=int(digits[:2]), minutes=int(digits[2:]))
                if zone[0] == "-":
                    offset = -offset
            try:
                moment = datetime(int(year), int(month), int(day), int(hour), int(minute), int(second),
                                  tzinfo=timezone(offset))
            except ValueError as e:
                raise ValueError(f"bad revoked_at {text!r}: {e}") from None
            return math.floor(moment.timestamp())  # fraction dropped: floor of a non-negative instant
    if isinstance(raw, float) and not math.isfinite(raw):
        raise ValueError(f"bad revoked_at {raw!r}")
    return math.floor(raw)


class _RevocationProvider:
    """``GET /iam/v3/oauth/revocationlist`` (client Basic credentials)."""

    def __init__(self, api: _ApiCaller) -> None:
        self._api = api

    async def get(self, ctx: ProviderContext) -> RevocationList:
        body = await self._api.get_json(ctx, "/iam/v3/oauth/revocationlist", bearer=False)
        if not isinstance(body, dict):
            raise ValueError("token validator: decode revocation list: not a JSON object")
        tokens = body.get("revoked_tokens")
        if tokens is None:
            # An absent filter is a malformed response, never "nothing revoked": raise here (fail closed) rather than
            # hand the validator parameters that BloomFilter rejects one hop later.
            raise ValueError("token validator: decode revocation list: revoked_tokens is missing")
        if isinstance(tokens, dict):
            filt = _bloom_params(tokens)
        else:
            raise ValueError("token validator: decode revocation list: revoked_tokens is not an object")
        users_raw = body.get("revoked_users")
        if users_raw is None:
            users_raw = []
        if not isinstance(users_raw, list):
            raise ValueError("token validator: decode revocation list: revoked_users is not a list")
        users: list[RevokedUser] = []
        for u in users_raw:
            if not isinstance(u, dict) or not isinstance(u.get("id"), str) or not u["id"]:
                raise ValueError(f"token validator: revoked user without id: {u!r}")
            try:
                at = _parse_revoked_at(u.get("revoked_at"))
            except ValueError as e:
                raise ValueError(f"token validator: revoked user {u['id']!r}: {e}") from None
            users.append(RevokedUser(u["id"], at))
        return RevocationList(filter=filt, revoked_users=users)


def _bloom_params(tokens: dict[str, Any]) -> BloomParams:
    m = tokens.get("m")
    k = tokens.get("k")
    bits = tokens.get("bits")
    if m is not None and not (_is_int(m) and 0 <= m <= _U64_MAX):
        raise ValueError(f"token validator: revoked_tokens.m is not an unsigned integer: {m!r}")
    if not (_is_int(k) and 0 <= k <= _U64_MAX):
        raise ValueError(f"token validator: revoked_tokens.k is not an unsigned integer: {k!r}")
    if bits is None:
        bits = []
    if not isinstance(bits, list):
        raise ValueError("token validator: revoked_tokens.bits is not a list")
    for b in bits:
        if not (_is_int(b) and 0 <= b <= _U64_MAX):
            raise ValueError(f"token validator: revoked_tokens.bits has a value that is not an unsigned 64-bit integer: {b!r}")
    return BloomParams(k=k, bits=bits, m=m)


# ---- roles ----

def _permissions(body: Any, what: str) -> list[Permission]:
    # The generated models read lowercase keys for roles but PascalCase for role overrides
    # (AccountcommonPermissionV1), and the BE is not consistent about it: read either.
    if not isinstance(body, dict):
        raise ValueError(f"token validator: decode {what}: not a JSON object")
    items = _key(body, "permissions")
    if items is None:
        return []
    if not isinstance(items, list):
        raise ValueError(f"token validator: decode {what}: permissions is not a list")
    out: list[Permission] = []
    for item in items:
        if not isinstance(item, dict):
            raise ValueError(f"token validator: decode {what}: permission is not an object")
        resource, action = _key(item, "resource"), _key(item, "action")
        if not isinstance(resource, str) or not resource:
            raise ValueError(f"token validator: decode {what}: permission without resource")
        if not _is_int(action):
            raise ValueError(f"token validator: decode {what}: permission action is not an integer: {action!r}")
        out.append(Permission(resource, action))
    return out


class _RolePermissionProvider:
    """``GET /iam/v3/admin/roles/{roleId}`` and the namespace role override permissions."""

    def __init__(self, api: _ApiCaller) -> None:
        self._api = api

    async def get_role(self, ctx: ProviderContext, role_id: str) -> list[Permission]:
        body = await self._api.get_json(ctx, "/iam/v3/admin/roles/{roleId}", bearer=True, path_params={"roleId": role_id})
        return _permissions(body, f"role {role_id!r}")

    async def get_role_override(self, ctx: ProviderContext, namespace: str, role_id: str) -> list[Permission]:
        # The BE answers 200 with the role's own permissions when the namespace has no override.
        body = await self._api.get_json(
            ctx, "/iam/v3/admin/namespaces/{namespace}/roleoverride/{roleId}/permissions", bearer=True,
            path_params={"namespace": namespace, "roleId": role_id},
        )
        return _permissions(body, f"role override {namespace!r}/{role_id!r}")


# ---- namespace context ----

class _NamespaceContextProvider:
    """``GET /basic/v1/admin/namespaces/{namespace}/context``."""

    def __init__(self, api: _ApiCaller) -> None:
        self._api = api

    async def get(self, ctx: ProviderContext, namespace: str) -> NamespaceContext:
        body = await self._api.get_json(
            ctx, "/basic/v1/admin/namespaces/{namespace}/context", bearer=True, path_params={"namespace": namespace}
        )
        if not isinstance(body, dict):
            raise ValueError(f"token validator: decode namespace context {namespace!r}: not a JSON object")
        model = _BasicNamespaceContext.from_dict(body)
        return NamespaceContext(
            namespace=model.namespace or "",
            type=model.type_ or "",
            publisher_namespace=model.publisher_namespace or "",
            studio_namespace=model.studio_namespace or "",
        )


__all__ = ["create_iam_token_validator"]
