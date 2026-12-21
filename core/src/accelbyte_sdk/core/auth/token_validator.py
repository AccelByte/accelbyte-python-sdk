# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Local access token validation: signature and times (``JwtValidator``), issuer/audience,
revocation, namespace and permissions. Port of the Go ``TokenValidator``.

``validate`` never raises: every failure is a ``Result`` whose ``ErrorContext.ags_code()``
is the ``Outcome`` name. Provider data is cached per source with a TTL, fetched by at most
one in-flight provider call per source (concurrent ``validate`` calls share it), and a
failure is never cached.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Generic, TypeVar

from accelbyte_sdk.core.auth.bloom import BloomFilter
from accelbyte_sdk.core.auth.claims import Claims, Permission
from accelbyte_sdk.core.auth.jwt_validator import JwtValidator
from accelbyte_sdk.core.auth.permission import match_permissions, replace_resource
from accelbyte_sdk.core.auth.providers import (
    NamespaceContext,
    ProviderContext,
    Providers,
)
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.logging.noop_debugger import NoOpDebugger
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.log_field import LogField
from accelbyte_sdk.core.types.result import AccelByteError, Result

T = TypeVar("T")

DEFAULT_REVOCATION_TTL = 300.0
DEFAULT_ROLE_PERMISSION_TTL = 3600.0
DEFAULT_NAMESPACE_CONTEXT_TTL = 3600.0
DEFAULT_STALE_GRACE = 600.0
DEFAULT_FETCH_TIMEOUT = 30.0


class Outcome(str, Enum):
    """Result class of ``TokenValidator.validate``; the failure's ``ags_code()``."""

    OK = "Ok"  # never carried by a failure
    UNAUTHENTICATED = "Unauthenticated"
    NAMESPACE_MISMATCH = "NamespaceMismatch"
    INSUFFICIENT_PERMISSIONS = "InsufficientPermissions"
    TOKEN_REVOKED = "TokenRevoked"
    USER_REVOKED = "UserRevoked"
    UNAVAILABLE = "Unavailable"


class FailurePolicy(Enum):
    """What happens when a provider fails and no cached value younger than the stale grace exists."""

    #: Default: the validation result is Unavailable.
    FAIL_CLOSED = "fail_closed"
    #: The revocation check is skipped. A failed role or namespace-context lookup never grants anything.
    FAIL_OPEN = "fail_open"


@dataclass
class TokenValidatorOptions:
    """Durations are seconds; a value <= 0 selects the default."""

    expected_issuer: str = ""  # exact match when set
    expected_audience: str = ""  # must be contained in the token's aud when set
    revocation_ttl: float = DEFAULT_REVOCATION_TTL
    role_permission_ttl: float = DEFAULT_ROLE_PERMISSION_TTL
    namespace_context_ttl: float = DEFAULT_NAMESPACE_CONTEXT_TTL
    #: How long past its TTL a cached value may still be served while its refresh fails:
    #: served while age (since the last successful fetch) < ttl + stale_grace.
    stale_grace: float = DEFAULT_STALE_GRACE
    #: Bounds every provider fetch, independent of the caller's cancellation.
    fetch_timeout: float = DEFAULT_FETCH_TIMEOUT
    failure_policy: FailurePolicy = FailurePolicy.FAIL_CLOSED
    #: Reject a token without a ``permissions`` claim (IAM omits it on refresh and ID tokens;
    #: access tokens always carry it, null for delegated ones). Default False (backend-agnostic);
    #: the IAM wrapper enables it.
    require_permissions_claim: bool = False
    #: Clock for cache TTL and stale grace only: returns epoch seconds or a datetime
    #: (default ``time.time``).
    now: Callable[[], float | datetime] | None = None


@dataclass
class ValidateOptions:
    """Per-call options of ``validate``."""

    #: When set with a non-empty resource, must be held by the token.
    permission: Permission | None = None
    #: Namespace of the server doing the check: compared with the token's extend_namespace
    #: and substituted for ``{namespace}`` in the requested resource. "" = unset.
    namespace: str = ""
    #: Only substituted for ``{userId}`` in the requested resource. "" = unset.
    user_id: str = ""
    #: Made available to the providers through ``ProviderContext.additional_headers``.
    additional_headers: Mapping[str, str] | None = None


def _fail(outcome: Outcome, message: str, cause: Exception | None = None) -> ErrorContext:
    kind = ErrorKind.SERVER_ERROR if outcome is Outcome.UNAVAILABLE else ErrorKind.AUTH_ERROR
    return ErrorContext(kind, f"{outcome.value}: {message}", ags_code=outcome.value, cause=cause)


def _consume(task: "asyncio.Future[Any]") -> None:
    if not task.cancelled():
        task.exception()  # retrieve so a late provider failure is not reported as unhandled


class _Cell(Generic[T]):
    """Caches one source with a TTL and runs at most one provider fetch at a time:
    concurrent callers share the in-flight fetch. Failures are never stored. The fetch runs
    in its own task, detached from any single caller's cancellation, under ``fetch_timeout``;
    the in-flight slot is always cleared when it finishes or times out (even if the provider
    swallows its cancellation)."""

    def __init__(self) -> None:
        self.value: T | None = None
        self.has = False
        self.fetched_at = 0.0
        self.inflight: asyncio.Future[tuple[T | None, Exception | None]] | None = None
        self.joined = 0  # callers that waited on a flight (test observability)

    async def get(
        self, v: "TokenValidator", ttl: float, what: str, fetch: Callable[[], Awaitable[T]]
    ) -> T:
        if self.has and v._now() - self.fetched_at < ttl:
            return self.value  # type: ignore[return-value]
        fl = self.inflight
        if fl is None:
            fl = asyncio.get_running_loop().create_future()
            self.inflight = fl
            v._spawn(self._lead(v, fl, fetch))
        self.joined += 1
        # shield: cancelling this caller must not cancel the flight the others share.
        val, err = await asyncio.shield(fl)
        if err is None:
            return val  # type: ignore[return-value]

        age = v._now() - self.fetched_at
        if self.has and age < ttl + v._opts.stale_grace:
            v._log.warn(
                "refresh failed; serving stale cached value",
                LogField("source", what),
                LogField("ageSeconds", int(age)),
                LogField("error", str(err)),
            )
            return self.value  # type: ignore[return-value]
        raise err

    async def _lead(
        self,
        v: "TokenValidator",
        fl: "asyncio.Future[tuple[T | None, Exception | None]]",
        fetch: Callable[[], Awaitable[T]],
    ) -> None:
        val: T | None = None
        err: Exception | None = None
        try:
            val = await v._run_fetch(fetch)
        except asyncio.CancelledError:
            err = RuntimeError("provider fetch cancelled")
            raise
        except Exception as e:  # provider failure, timeout or bad data
            err = e
        finally:
            # Releasing the slot and resolving the future must not depend on the user clock.
            try:
                if err is None:
                    self.fetched_at = v._now()
                    self.value, self.has = val, True
            except Exception as e:  # a raising clock: report it, do not hang the waiters
                err = e
            finally:
                self.inflight = None
                if not fl.done():
                    fl.set_result((val, err))


class _RevocationState:
    def __init__(self, flt: BloomFilter, users: dict[str, int]) -> None:
        self.filter = flt
        self.users = users


class TokenValidator:
    """Validates access tokens locally. Safe for concurrent use from one event loop.

    A validator instance belongs to a single event loop: its in-flight fetch slots hold
    futures of the loop that first used them, so do not share one instance across loops or
    threads (create one per loop).

    ``jwt_validator`` verifies signature and times; ``providers`` supply the revocation
    list and, when a permission is requested, roles and namespace contexts.
    """

    def __init__(
        self,
        jwt_validator: JwtValidator | None,
        providers: Providers,
        options: TokenValidatorOptions | None = None,
        debugger: Debugger | None = None,
    ) -> None:
        o = options or TokenValidatorOptions()
        self._opts = TokenValidatorOptions(
            expected_issuer=o.expected_issuer,
            expected_audience=o.expected_audience,
            revocation_ttl=o.revocation_ttl if o.revocation_ttl > 0 else DEFAULT_REVOCATION_TTL,
            role_permission_ttl=o.role_permission_ttl if o.role_permission_ttl > 0 else DEFAULT_ROLE_PERMISSION_TTL,
            namespace_context_ttl=(
                o.namespace_context_ttl if o.namespace_context_ttl > 0 else DEFAULT_NAMESPACE_CONTEXT_TTL
            ),
            stale_grace=o.stale_grace if o.stale_grace > 0 else DEFAULT_STALE_GRACE,
            fetch_timeout=o.fetch_timeout if o.fetch_timeout > 0 else DEFAULT_FETCH_TIMEOUT,
            failure_policy=o.failure_policy,
            require_permissions_claim=o.require_permissions_claim,
            now=o.now or time.time,
        )
        self._jwt = jwt_validator
        self._providers = providers
        self._log: Debugger = debugger or NoOpDebugger()
        self._revocation: _Cell[_RevocationState] = _Cell()
        self._roles: dict[str, _Cell[list[Permission]]] = {}
        self._ns_ctx: dict[str, _Cell[NamespaceContext | None]] = {}
        self._tasks: set[asyncio.Task[None]] = set()

    # ---- infrastructure -------------------------------------------------------------

    def _now(self) -> float:
        t = self._opts.now()  # type: ignore[misc]
        return t.timestamp() if isinstance(t, datetime) else float(t)

    def _spawn(self, coro: Awaitable[None]) -> None:
        task = asyncio.ensure_future(coro)
        self._tasks.add(task)  # strong reference until done
        task.add_done_callback(self._tasks.discard)

    async def _run_fetch(self, fetch: Callable[[], Awaitable[T]]) -> T:
        task: asyncio.Future[T] = asyncio.ensure_future(fetch())
        try:
            done, _ = await asyncio.wait({task}, timeout=self._opts.fetch_timeout)
        except asyncio.CancelledError:
            task.cancel()
            task.add_done_callback(_consume)
            raise
        if task in done:
            return task.result()
        # Do not await the cancelled task: a provider that swallows cancellation must not
        # keep the in-flight slot occupied.
        task.cancel()
        task.add_done_callback(_consume)
        raise asyncio.TimeoutError(f"provider fetch timed out after {self._opts.fetch_timeout}s")

    # ---- validate -------------------------------------------------------------------

    async def validate(self, token: str, options: ValidateOptions | None = None) -> Result[Claims]:
        """Check ``token``. Order: signature/exp/iat, iss/aud, revocation (token, then
        user), namespace, permission. Returns the claims, or a failure whose
        ``ags_code()`` is an ``Outcome`` name. Never raises."""
        o = options or ValidateOptions()
        ctx = ProviderContext(additional_headers=o.additional_headers)
        if self._jwt is None:
            return Result.failure(_fail(Outcome.UNAUTHENTICATED, "no jwt validator configured"))
        try:
            verified = await self._jwt.validate_claims(token)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            return Result.failure(_fail(Outcome.UNAUTHENTICATED, f"token verification failed: {e}", e))
        if verified.is_err():
            inner = verified.err
            assert inner is not None
            return Result.failure(_fail(Outcome.UNAUTHENTICATED, inner.message(), AccelByteError(inner)))
        claims = verified.ok
        assert claims is not None
        try:
            return await self._validate_claims(ctx, token, o, claims)
        except asyncio.CancelledError:
            raise
        except Exception as e:  # a bug or bad provider data must never escape as an exception
            self._log.warn("token validation failed unexpectedly", LogField("error", repr(e)))
            return Result.failure(_fail(Outcome.UNAVAILABLE, f"internal error: {e}", e))

    async def _validate_claims(
        self, ctx: ProviderContext, token: str, o: ValidateOptions, claims: Claims
    ) -> Result[Claims]:
        opts = self._opts
        if opts.expected_issuer and claims.issuer != opts.expected_issuer:
            return Result.failure(
                _fail(Outcome.UNAUTHENTICATED, f"issuer {claims.issuer!r} does not match the expected issuer"))
        if opts.expected_audience and opts.expected_audience not in claims.audience:
            return Result.failure(
                _fail(Outcome.UNAUTHENTICATED, f"audience does not contain {opts.expected_audience!r}"))
        if opts.require_permissions_claim and not claims.has_permissions_claim:
            return Result.failure(
                _fail(Outcome.UNAUTHENTICATED, "token is not an access token (no permissions claim)"))

        failure = await self._check_revocation(ctx, token, claims)
        if failure is not None:
            return Result.failure(failure)

        if claims.extend_namespace and o.namespace and claims.extend_namespace != o.namespace:
            return Result.failure(_fail(
                Outcome.NAMESPACE_MISMATCH,
                f"token extend_namespace {claims.extend_namespace!r} differs from server namespace {o.namespace!r}"))

        if o.permission is not None and o.permission.resource:
            failure = await self._check_permission(ctx, claims, o)
            if failure is not None:
                return Result.failure(failure)
        return Result.success(claims)

    async def _check_revocation(self, ctx: ProviderContext, token: str, claims: Claims) -> ErrorContext | None:
        async def fetch() -> _RevocationState:
            provider = self._providers.revocation
            if provider is None:
                raise RuntimeError("no revocation list provider configured")
            rl = await provider.get(ctx)
            if rl is None:
                raise RuntimeError("revocation list provider returned nothing")
            flt = BloomFilter(rl.filter.m, rl.filter.k, rl.filter.bits)
            users: dict[str, int] = {}
            for u in rl.revoked_users:
                if u.id not in users or u.revoked_at > users[u.id]:
                    users[u.id] = u.revoked_at
            return _RevocationState(flt, users)

        try:
            st = await self._revocation.get(self, self._opts.revocation_ttl, "revocation list", fetch)
        except Exception as e:
            if self._opts.failure_policy is FailurePolicy.FAIL_OPEN:
                self._log.warn(
                    "revocation list unavailable; failing open (token not checked for revocation)",
                    LogField("error", str(e)))
                return None
            return _fail(Outcome.UNAVAILABLE, f"revocation list: {e}", e)
        if st.filter.might_contain(token):
            return _fail(Outcome.TOKEN_REVOKED, "token is revoked")
        if claims.subject:
            at = st.users.get(claims.subject)
            if at is not None and at >= claims.issued_at:
                return _fail(Outcome.USER_REVOKED, "user is revoked")
        return None

    async def _check_permission(self, ctx: ProviderContext, claims: Claims, o: ValidateOptions) -> ErrorContext | None:
        assert o.permission is not None
        if not claims.namespace:
            return _fail(Outcome.INSUFFICIENT_PERMISSIONS, "token namespace is empty")
        wanted = replace_resource(o.permission.resource, o.namespace, o.user_id)
        action = o.permission.action
        # The user_id option is the only source for {userId} in the requested resource; an
        # unresolved placeholder must never match (not even a grant holding the same text).
        if "{userId}" in wanted:
            return _fail(
                Outcome.INSUFFICIENT_PERMISSIONS,
                f"requested resource {wanted} still contains {{userId}}; no user_id option given")

        fail_open = self._opts.failure_policy is FailurePolicy.FAIL_OPEN
        ctxs: dict[str, NamespaceContext] = {}
        try:
            nc = await self._namespace_context(ctx, claims.namespace)
        except Exception as e:
            if not fail_open:
                return _fail(Outcome.UNAVAILABLE, f"namespace context {claims.namespace!r}: {e}", e)
            # As in Go v1, a failed context lookup fails the whole permission check; under
            # fail-open that is a denial, never a grant.
            self._log.warn(
                "namespace context unavailable; permission denied (fail-open never grants)",
                LogField("namespace", claims.namespace), LogField("error", str(e)))
            return _fail(Outcome.INSUFFICIENT_PERMISSIONS, f"namespace context {claims.namespace!r}: {e}", e)
        if nc is not None:
            ctxs[claims.namespace] = nc

        if match_permissions(claims.permissions, wanted, action, ctxs):
            return None

        last_err: Exception | None = None

        async def collect(namespace: str, role_id: str, fill_namespace: str) -> list[Permission]:
            nonlocal last_err
            try:
                perms = await self._role_permissions(ctx, namespace, role_id)
            except Exception as e:
                last_err = e
                self._log.warn(
                    "role permissions unavailable; role contributes no grant",
                    LogField("role", role_id), LogField("error", str(e)))
                return []
            return [
                Permission(replace_resource(p.resource, fill_namespace, claims.subject), p.action) for p in perms
            ]

        # Entries need a subject (client-credentials tokens have none).
        if claims.subject and claims.namespace_roles:
            granted: list[Permission] = []
            for nr in claims.namespace_roles:
                granted += await collect(nr.namespace.removesuffix("-"), nr.role_id, nr.namespace)
            if match_permissions(granted, wanted, action, ctxs):
                return None

        if claims.roles:
            granted = []
            for role_id in claims.roles:
                granted += await collect(claims.namespace, role_id, claims.namespace)
            if match_permissions(granted, wanted, action, ctxs):
                return None

        if last_err is not None and not fail_open:
            return _fail(Outcome.UNAVAILABLE, f"role permissions: {last_err}", last_err)
        return _fail(Outcome.INSUFFICIENT_PERMISSIONS, f"permission {wanted} (action {action}) not granted")

    async def _role_permissions(self, ctx: ProviderContext, namespace: str, role_id: str) -> list[Permission]:
        key = f"role:{role_id}" if namespace == "*" else f"override:{namespace}:{role_id}"
        cell = self._roles.setdefault(key, _Cell())

        async def fetch() -> list[Permission]:
            roles = self._providers.roles
            if roles is None:
                raise RuntimeError("no role permission provider configured")
            if namespace == "*":
                perms = await roles.get_role(ctx, role_id)
            else:
                perms = await roles.get_role_override(ctx, namespace, role_id)
            return list(perms or [])

        return await cell.get(self, self._opts.role_permission_ttl, f"role {key}", fetch)

    async def _namespace_context(self, ctx: ProviderContext, namespace: str) -> NamespaceContext | None:
        cell = self._ns_ctx.setdefault(namespace, _Cell())

        async def fetch() -> NamespaceContext | None:
            provider = self._providers.namespace_contexts
            if provider is None:
                raise RuntimeError("no namespace context provider configured")
            return await provider.get(ctx, namespace)

        return await cell.get(self, self._opts.namespace_context_ttl, f"namespace context {namespace}", fetch)
