# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Handwritten login orchestration over the generated ``Oauth2Resource``.

Every successful login stores the token in ``sdk.credentials`` and wires automatic
refresh. Only generated, non-deprecated operations are called: ``grant_token`` (v4),
``grant_by_platform`` (v4), ``generate_token_for_headless_account`` (v4),
``verify_mfa_code`` (v4), ``authenticate_with_link`` (v4), ``login_simultaneous`` (v4),
``exchange_token`` (v4), ``logout`` and ``revoke_token``.

Logins are idempotent and serialised. A login whose identity (grant, arguments, configured
client) matches the held token, which is still valid for 30 s, returns that token with no
grant unless ``force=True``. Concurrent identical logins join one flight and share its
result; a different login waits for the flight, then re-evaluates. ``logout()`` is not
serialised with logins; a login that completes after a logout is discarded.

Every login validates the access token (RS256 + JWKS, Porting guide section 19) before
``store_token``; refresh never does. A ``202`` login-queue ticket is polled until the
position reaches 0 (see ``on_queue_update``), then claimed; cancelling the login
cancels the ticket.
"""

from __future__ import annotations

import asyncio
import hashlib
import inspect
import json
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING, Any, TypeVar

from accelbyte_sdk.core.auth.errors import RefreshTokenRejected
from accelbyte_sdk.core.auth.jwt_validator import JwksCache, JwtValidator
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, RequestInfo
from accelbyte_sdk.core.types.result import AccelByteError, Result
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.services.iam import Iam
from accelbyte_sdk.services.iam.models import (
    OauthmodelLoginQueueTicketResponse,
    OauthmodelTokenWithDeviceCookieResponse,
)

from . import _token_mapper

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK
    from accelbyte_sdk.services.iam.oauth2 import Oauth2Resource

T = TypeVar("T")
RefreshFn = Callable[[str | None], Awaitable[TokenData]]

GRANT_ENDPOINT = "/iam/v4/oauth/token"
PLATFORM_ENDPOINT = "/iam/v4/oauth/platforms/{platformId}/token"
HEADLESS_ENDPOINT = "/iam/v4/oauth/headless/token"
MFA_VERIFY_ENDPOINT = "/iam/v4/oauth/mfa/verify"
AUTHENTICATE_WITH_LINK_ENDPOINT = "/iam/v4/oauth/authenticateWithLink"
SIMULTANEOUS_ENDPOINT = "/iam/v4/oauth/simultaneousLogin"
TOKEN_EXCHANGE_ENDPOINT = "/iam/v4/oauth/token/exchange"
LOGOUT_ENDPOINT = "/iam/v3/logout"
REVOKE_ENDPOINT = "/iam/v3/oauth/revoke"
NO_ACCESS_TOKEN_MESSAGE = "no access token in grant response"
QUEUE_TICKET_GRANT_TYPE = "urn:ietf:params:oauth:grant-type:login_queue_ticket"
QUEUE_UNSUPPORTED_MESSAGE = (
    "login queue ticket received but the generated services cannot poll it "
    "(needs LoginQueue ticket_id support)"
)
_DEFAULT_POLL_SECONDS = 5.0
# A held token is reused only while it stays valid for at least this long.
EXPIRY_SKEW_SECONDS = 30
# Sentinel: build the default validator. Pass ``jwt_validator=None`` to disable validation.
_DEFAULT_VALIDATOR: Any = object()
DEVICE_PLATFORM_ID = "device"
DEVICE_ID_UNAVAILABLE_MESSAGE = "device id unavailable"
SESSION_ENDED_MESSAGE = "session ended by logout"
NO_STORED_REFRESH_TOKEN_MESSAGE = "no usable stored refresh token"

# IAM answers these for a refresh token that can never succeed.
_REJECTED_REFRESH_STATUSES = (400, 401)


@dataclass(frozen=True)
class QueueUpdate:
    """Login-queue progress, passed to ``on_queue_update`` on every poll."""

    position: int
    estimated_wait_seconds: int
    ticket_id: str


QueueCallback = Callable[[QueueUpdate], "Awaitable[None] | None"]


class OAuth2Wrapper:
    """Logs in and out, storing tokens in ``sdk.credentials``.

    Reach it through ``Wrappers(sdk).iam.oauth2``. Logins return ``Result[TokenData]``;
    ``logout()`` always returns ``Ok``.
    """

    def __init__(
        self,
        sdk: AccelByteSDK,
        oauth2: Oauth2Resource | None = None,
        *,
        jwt_validator: JwtValidator | None = _DEFAULT_VALIDATOR,
        on_queue_update: QueueCallback | None = None,
        login_queue: Any | None = None,
    ) -> None:
        self._sdk = sdk
        self._oauth2 = oauth2 if oauth2 is not None else Iam(sdk).oauth2
        self._jwt_validator: JwtValidator | None = (
            JwtValidator(JwksCache.for_sdk(sdk)) if jwt_validator is _DEFAULT_VALIDATOR else jwt_validator
        )
        #: Optional progress callback for a queued login (sync or async).
        self.on_queue_update = on_queue_update
        self._login_queue = login_queue
        # The single in-flight login: (identity key, task). Same-key callers join it; others
        # wait for it to finish and re-evaluate.
        self._flight: tuple[str, asyncio.Task[Result[TokenData]]] | None = None
        # Identity key of the login that produced the held token (never the secrets). Kept
        # across background refresh, cleared by logout().
        self._identity: str | None = None
        # Latest token held by the credential manager, including tokens stored by refresh.
        self._current: TokenData | None = None
        # Bumped by every logout(). Refresh functions capture the epoch current when the
        # login's token is stored and refuse to run (or, if already in flight, discard
        # and revoke their result) once it has moved on. set_refresh_fn(None) alone does
        # not stop a refresh that is already running.
        self._session_epoch = 0
        sdk.credentials.add_token_listener(f"sdk-wrappers.oauth2@{id(self):x}", self._on_token)

    def _on_token(self, token: TokenData | None) -> None:
        self._current = token
        # Namespace header tracks the latest stored token (login and refresh); logout reverts it.
        header = getattr(self._sdk, "namespace_header", None)
        if header is not None and hasattr(header, "set"):
            if token is None:
                header.set(None)
            elif token.namespace:
                header.set(token.namespace)

    # ── logins ────────────────────────────────────────────────────────────────

    async def login_with_password(self, username: str, password: str, *, force: bool = False) -> Result[TokenData]:
        """User login with the ``password`` grant (username and password).

        The held token is renewed with the refresh token the grant returns.
        """
        return await self._grant_login(
            self._refresh_user_token, force=force, grant_type="password", username=username, password=password
        )

    async def login_client(self, *, force: bool = False) -> Result[TokenData]:
        """Client-credentials login using the client id and secret from config."""
        # The grant issues no refresh token, so renewal re-runs the same grant.
        return await self._grant_login(
            self._refresh_client_token,
            keep_fn_without_refresh_token=True,
            force=force,
            grant_type="client_credentials",
        )

    async def login_with_refresh_token(self, refresh_token: str, *, force: bool = False) -> Result[TokenData]:
        """Log in with the ``refresh_token`` grant, using the given ``refresh_token``.

        A rejected token (IAM answers 400 or 401) fails the login like any other grant error.
        """
        return await self._grant_login(
            self._refresh_user_token, force=force, grant_type="refresh_token", refresh_token=refresh_token
        )

    async def login_with_stored_refresh_token(self, *, force: bool = False) -> Result[TokenData]:
        """Log in with the refresh token persisted by the SDK's token storage.

        Works with default wiring: the refresh function is installed by this login, so
        no earlier login is needed. Fails with ``AUTH_ERROR`` when nothing usable is
        stored (none, expired, or written on another device); the caller then falls back
        to a normal login. A rejected stored token fails the same way as
        ``login_with_refresh_token``.
        """
        load = getattr(self._sdk.credentials, "load_stored_refresh_token", None)
        refresh_token = await load() if callable(load) else None
        if not refresh_token:
            return Result.failure(_error(ErrorKind.AUTH_ERROR, NO_STORED_REFRESH_TOKEN_MESSAGE, GRANT_ENDPOINT))
        return await self.login_with_refresh_token(refresh_token, force=force)

    async def login_with_authorization_code(
        self,
        code: str,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        *,
        force: bool = False,
    ) -> Result[TokenData]:
        """``code_verifier`` and ``redirect_uri`` may be ``None`` when the client does not use them."""
        return await self._grant_login(
            self._refresh_user_token,
            force=force,
            grant_type="authorization_code",
            code=code,
            code_verifier=code_verifier,
            redirect_uri=redirect_uri,
        )

    async def login_with_platform(
        self, platform_id: str, platform_token: str, *, force: bool = False
    ) -> Result[TokenData]:
        """Platform login: exchanges ``platform_token`` of the platform ``platform_id`` for a token.

        Calls the v4 ``grant_by_platform`` operation; a ``202`` login-queue ticket is
        polled and claimed like for the other logins.
        """
        return await self._platform_login(force, platform_id=platform_id, platform_token=platform_token)

    async def login_with_device_id(self, *, force: bool = False) -> Result[TokenData]:
        """Device login; the device id comes from ``sdk.device_id_provider``."""
        device_id = self._device_id()
        if device_id is None:
            return Result.failure(_error(ErrorKind.CONFIG_ERROR, DEVICE_ID_UNAVAILABLE_MESSAGE, PLATFORM_ENDPOINT))
        # The server accepts exactly one of device_id and platform_token for the device platform.
        return await self._platform_login(force, platform_id=DEVICE_PLATFORM_ID, device_id=device_id)

    async def generate_token_for_headless_account(self, linking_token: str, *, force: bool = False) -> Result[TokenData]:
        """Creates a headless account from a platform linking token and logs in as it."""
        return await self._union_login(
            lambda: self._oauth2.generate_token_for_headless_account(linking_token=linking_token),
            "headless",
            HEADLESS_ENDPOINT,
            force,
            linking_token=linking_token,
        )

    async def verify_mfa_code(
        self, code: str, factor: str, mfa_token: str, remember_device: bool = False, *, force: bool = False
    ) -> Result[TokenData]:
        """Completes a login that was stopped for a 2FA challenge."""
        return await self._union_login(
            lambda: self._oauth2.verify_mfa_code(
                code=code, factor=factor, mfa_token=mfa_token, remember_device=remember_device
            ),
            "mfa",
            MFA_VERIFY_ENDPOINT,
            force,
            code=code,
            factor=factor,
            mfa_token=mfa_token,
            remember_device=remember_device,
        )

    async def authenticate_with_link(
        self, linking_token: str, username: str, password: str, *, force: bool = False
    ) -> Result[TokenData]:
        """Authenticates a user and links the platform account; uses the configured client id."""
        client_id = self._sdk.config.client_id()
        return await self._union_login(
            lambda: self._oauth2.authenticate_with_link(
                client_id=client_id, linking_token=linking_token, password=password, username=username
            ),
            "authenticate_with_link",
            AUTHENTICATE_WITH_LINK_ENDPOINT,
            force,
            client_id=client_id,
            linking_token=linking_token,
            username=username,
            password=password,
        )

    async def login_simultaneous(
        self,
        native_platform: str,
        native_platform_ticket: str,
        simultaneous_platform: str | None = None,
        simultaneous_ticket: str | None = None,
        *,
        force: bool = False,
    ) -> Result[TokenData]:
        """Logs in with a native platform ticket and, optionally, a second platform's ticket."""
        return await self._union_login(
            lambda: self._oauth2.login_simultaneous(
                native_platform=native_platform,
                native_platform_ticket=native_platform_ticket,
                simultaneous_platform=simultaneous_platform,
                simultaneous_ticket=simultaneous_ticket,
            ),
            "simultaneous",
            SIMULTANEOUS_ENDPOINT,
            force,
            native_platform=native_platform,
            native_platform_ticket=native_platform_ticket,
            simultaneous_platform=simultaneous_platform,
            simultaneous_ticket=simultaneous_ticket,
        )

    async def exchange_token(self, code: str, *, force: bool = False) -> Result[TokenData]:
        """Exchanges a one-time code (from ``request_token_exchange_code``) for a token."""
        return await self._union_login(
            lambda: self._oauth2.exchange_token(code=code),
            "exchange",
            TOKEN_EXCHANGE_ENDPOINT,
            force,
            code=code,
        )

    async def _union_login(
        self,
        operation: Callable[[], Awaitable[Result[Any]]],
        label: str,
        endpoint: str,
        force: bool,
        **identity: Any,
    ) -> Result[TokenData]:
        """Login through a generated operation that answers 200 (token) or 202 (queue ticket)."""

        async def call() -> Result[Any]:
            return await self._queued(await operation())

        return await self._login(
            call,
            _token_mapper.from_platform,
            endpoint,
            self._refresh_user_token,
            False,
            key=_fingerprint(label, identity, self._client_credentials()),
            force=force,
        )

    def _device_id(self) -> str | None:
        provider = getattr(self._sdk, "device_id_provider", None)
        if provider is None:
            return None
        try:
            device_id = provider.get_device_id()
        except Exception:
            return None
        return device_id if device_id and device_id.strip() else None

    async def _grant_login(
        self,
        refresh_fn: RefreshFn,
        keep_fn_without_refresh_token: bool = False,
        force: bool = False,
        **form: Any,
    ) -> Result[TokenData]:
        return await self._login(
            lambda: self._grant_with_queue(form),
            _token_mapper.from_grant,
            GRANT_ENDPOINT,
            refresh_fn,
            keep_fn_without_refresh_token,
            key=_fingerprint("grant", form, self._client_credentials()),
            force=force,
        )

    async def _platform_login(self, force: bool = False, **form: Any) -> Result[TokenData]:
        return await self._login(
            lambda: self._grant_by_platform_with_queue(form),
            _token_mapper.from_platform,
            PLATFORM_ENDPOINT,
            self._refresh_user_token,
            False,
            key=_fingerprint("platform", form, self._client_credentials()),
            force=force,
        )

    def _client_credentials(self) -> tuple[str | None, str | None]:
        config = self._sdk.config
        try:
            return (config.client_id(), config.client_secret())
        except Exception:
            return (None, None)

    # ── logout ────────────────────────────────────────────────────────────────

    async def logout(self) -> Result[None]:
        """Ends the session and always returns ``Ok``.

        Bumps the session epoch (so refreshes already scheduled or in flight fail instead
        of storing or leaking a new token), detaches the refresh function, logs out
        server-side, revokes the refresh and access tokens, then always clears the local token.
        Server-side failures are ignored.
        """
        self._session_epoch += 1
        self._identity = None
        # Detach the in-flight login (it discards its own result via the epoch check) so a
        # login started after logout neither joins nor waits for it.
        self._flight = None
        creds = self._sdk.credentials
        token = self._current
        if token is None:
            await creds.clear_token()
            return Result.success(None)
        # The generated logout gets its bearer token from get_valid_token(), and the HTTP
        # pipeline refreshes once on 401. Detaching refresh keeps both from renewing an
        # expired token just to log it out.
        creds.set_refresh_fn(None)
        try:
            # The server logout needs a user token; a client-credentials token (no user id) gets 401.
            if token.user_id:
                await _invoke(self._oauth2.logout, LOGOUT_ENDPOINT)
            await self._revoke(token.refresh_token)
            await self._revoke_late_stored_refresh_token(token.refresh_token)
            # Always revoke the access token too: client-credentials tokens are only revoked this
            # way, and for user sessions logout revokes it only when REVOKE_TOKEN_ON_LOGOUT_ENABLED.
            await self._revoke(token.access_token)
        finally:
            await creds.clear_token()
        return Result.success(None)

    async def _revoke_late_stored_refresh_token(self, already_revoked: str | None) -> None:
        """Closes a narrow window: a refresh may pass the post-grant epoch check and have
        its token stored after logout() read the token it is revoking. Revokes the latest
        refresh token too, if it is set and differs from the one just revoked."""
        latest = self._current
        latest_refresh_token = latest.refresh_token if latest is not None else None
        if latest_refresh_token and latest_refresh_token != already_revoked:
            await self._revoke(latest_refresh_token)

    async def _revoke(self, token: str | None) -> None:
        if not token or not token.strip():
            return
        await _invoke(lambda: self._oauth2.revoke_token(token=token), REVOKE_ENDPOINT)

    # ── internals ─────────────────────────────────────────────────────────────

    async def _login(
        self,
        call: Callable[[], Awaitable[Result[Any]]],
        mapper: Callable[[Any], TokenData],
        endpoint: str,
        refresh_fn: RefreshFn,
        keep_fn_without_refresh_token: bool,
        key: str,
        force: bool = False,
    ) -> Result[TokenData]:
        """``keep_fn_without_refresh_token`` is True only for login_client(), whose grant
        never has a refresh token but whose renewal re-runs the client-credentials grant.

        Shared entry for every login: held-token shortcut (skipped by ``force``), joining an
        in-flight login of the same identity, otherwise waiting for any other in-flight
        login and then re-evaluating."""
        while True:
            if not force and self._holds_valid_token(key):
                return Result.success(self._current)  # type: ignore[arg-type]
            flight = self._flight
            if flight is None:
                break
            flight_key, flight_task = flight
            if not force and flight_key == key:
                # Join: share the flight's result. Cancelling this wait must not cancel it.
                try:
                    return await asyncio.shield(flight_task)
                except asyncio.CancelledError:
                    if flight_task.cancelled() and not _is_cancelling():
                        continue  # the flight's owner was cancelled, not this call: re-evaluate
                    raise
            # Different identity (or forced): wait for the flight to end, then re-evaluate.
            await asyncio.wait([flight_task])
        task = asyncio.ensure_future(
            self._run_flight(
                call, mapper, endpoint, refresh_fn, keep_fn_without_refresh_token, key, self._session_epoch
            )
        )
        self._flight = (key, task)
        # Awaited directly: cancelling the owning login cancels the grant / queue ticket.
        return await task

    def _holds_valid_token(self, key: str) -> bool:
        token = self._current
        if token is None or self._identity is None or self._identity != key:
            return False
        expires_at = token.issued_at + timedelta(seconds=token.expires_in)
        return datetime.now(timezone.utc) + timedelta(seconds=EXPIRY_SKEW_SECONDS) < expires_at

    async def _run_flight(
        self,
        call: Callable[[], Awaitable[Result[Any]]],
        mapper: Callable[[Any], TokenData],
        endpoint: str,
        refresh_fn: RefreshFn,
        keep_fn_without_refresh_token: bool,
        key: str,
        epoch: int,
    ) -> Result[TokenData]:
        task = asyncio.current_task()
        try:
            result = await self._login_serialised(
                call, mapper, endpoint, refresh_fn, keep_fn_without_refresh_token, key, epoch
            )
            return result
        finally:
            # Release the slot (success, error or cancel) unless logout() already detached it.
            if self._flight is not None and self._flight[1] is task:
                self._flight = None

    async def _login_serialised(
        self,
        call: Callable[[], Awaitable[Result[Any]]],
        mapper: Callable[[Any], TokenData],
        endpoint: str,
        refresh_fn: RefreshFn,
        keep_fn_without_refresh_token: bool,
        key: str,
        epoch: int,
    ) -> Result[TokenData]:
        mapped = _to_token_result(await _invoke(call, endpoint), mapper, endpoint)
        if mapped.is_err():
            return mapped
        token = mapped.ok
        # Validate before anything is stored (section 19). Refresh never reaches this point.
        if self._jwt_validator is not None:
            validated = await self._jwt_validator.validate(token.access_token)
            if validated.is_err():
                return Result.failure(validated.err)  # type: ignore[arg-type]
        if self._session_epoch != epoch:
            # logout() ran while this login was in flight: do not resurrect the session.
            await self._revoke(token.refresh_token)
            return Result.failure(_error(ErrorKind.AUTH_ERROR, SESSION_ENDED_MESSAGE, endpoint))
        has_refresh_token = bool(token.refresh_token and token.refresh_token.strip())
        installed = (
            self._guarded_refresh_fn(refresh_fn)
            if has_refresh_token or keep_fn_without_refresh_token
            else None
        )
        creds = self._sdk.credentials
        # Must precede store_token: the proactive refresh runs refresh_fn, and without
        # one a stored token can never be renewed.
        creds.set_refresh_fn(installed)
        await creds.store_token(token)
        if self._session_epoch == epoch:
            self._identity = key
        sync_time = getattr(self._sdk, "sync_server_time_in_background", None)
        if callable(sync_time):
            sync_time()  # fire-and-forget (section 20)
        return mapped

    # ── login queue ───────────────────────────────────────────────────────────

    async def _grant_with_queue(self, form: dict[str, Any]) -> Result[Any]:
        """v4 grant. A ``202`` ticket is polled to the front and claimed."""
        return await self._queued(await self._oauth2.grant_token(**form))

    async def _grant_by_platform_with_queue(self, form: dict[str, Any]) -> Result[Any]:
        return await self._queued(await self._oauth2.grant_by_platform(**form))

    async def _grant_token_only(self, form: dict[str, Any]) -> Result[Any]:
        """A grant whose 202 is not waited out (refresh): the token model, or none."""
        result = await self._oauth2.grant_token(**form)
        return result if result.is_err() else Result.success(result.ok.ok if result.ok is not None else None)

    async def _queued(self, result: Result[Any]) -> Result[Any]:
        """Unwraps the generated 200/202 union: the token model, or the token claimed after the queue."""
        if result.is_err():
            return result
        union = result.ok
        if union is None:
            return Result.success(None)
        if union.ok is None and union.accepted is not None:
            return await self._await_queue(union.accepted)
        return Result.success(union.ok)

    async def _await_queue(self, ticket: OauthmodelLoginQueueTicketResponse) -> Result[Any]:
        queue = self._queue_api()
        if queue is None:
            return Result.failure(_error(ErrorKind.CONFIG_ERROR, QUEUE_UNSUPPORTED_MESSAGE, GRANT_ENDPOINT))
        ticket_id = ticket.ticket
        position = ticket.position
        wait = ticket.estimated_waiting_time_in_seconds
        poll = ticket.player_polling_time_in_seconds
        namespace = self._sdk.config.namespace()
        try:
            while True:
                await self._notify_queue(QueueUpdate(position or 0, wait or 0, ticket_id))
                if position is not None and position <= 0:
                    break
                await asyncio.sleep(float(poll) if poll and poll > 0 else _DEFAULT_POLL_SECONDS)
                refreshed = await queue.queue.refresh_ticket(ticket_id=ticket_id, namespace=namespace)
                if refreshed.is_err():
                    await self._cancel_ticket(queue, ticket_id, namespace)
                    return Result.failure(refreshed.err)  # type: ignore[arg-type]
                info = refreshed.ok
                position = info.position  # type: ignore[union-attr]
                wait = info.estimated_waiting_time_in_seconds  # type: ignore[union-attr]
                poll = info.player_polling_time_in_seconds  # type: ignore[union-attr]
        except asyncio.CancelledError:
            await asyncio.shield(self._cancel_ticket(queue, ticket_id, namespace))
            raise
        claimed = await self._oauth2.grant_token(
            grant_type=QUEUE_TICKET_GRANT_TYPE, login_queue_ticket=ticket_id
        )
        if claimed.is_err():
            return claimed
        union = claimed.ok
        if union is None:
            return Result.success(None)
        if union.ok is None and union.accepted is not None:
            # Still queued: wait on the reissued ticket.
            return await self._await_queue(union.accepted)
        return Result.success(union.ok)

    async def _notify_queue(self, update: QueueUpdate) -> None:
        callback = self.on_queue_update
        if callback is None:
            return
        try:
            outcome = callback(update)
            if inspect.isawaitable(outcome):
                await outcome
        except Exception as e:  # a faulty callback must not abort the login
            self._sdk.debugger.warn(f"on_queue_update callback raised: {e!r}")

    def _queue_api(self) -> Any | None:
        """The generated LoginQueue service, if it supports ticket-authenticated calls."""
        queue = self._login_queue
        if queue is None:
            try:
                from accelbyte_sdk.services.login_queue import LoginQueue
            except ImportError:
                return None
            queue = self._login_queue = LoginQueue(self._sdk)
        params = inspect.signature(queue.queue.refresh_ticket).parameters
        return queue if "ticket_id" in params else None

    async def _cancel_ticket(self, queue: Any, ticket_id: str, namespace: str) -> None:
        try:
            await queue.queue.cancel_ticket(ticket_id=ticket_id, namespace=namespace)
        except Exception as e:
            self._sdk.debugger.warn(f"cancelling login queue ticket failed: {e!r}")

    def _guarded_refresh_fn(self, refresh_fn: RefreshFn) -> RefreshFn:
        """Wraps ``refresh_fn`` with the session-epoch guard, capturing the current epoch."""
        captured_epoch = self._session_epoch

        async def guarded(refresh_token: str | None) -> TokenData:
            if self._session_epoch != captured_epoch:
                raise _session_ended()
            try:
                new_token = await refresh_fn(refresh_token)
            except Exception:
                # A RefreshTokenRejected here would make the credential manager drop
                # whatever session is current, which may already be a newer login.
                if self._session_epoch != captured_epoch:
                    raise _session_ended() from None
                raise
            if self._session_epoch != captured_epoch:
                await self._revoke(new_token.refresh_token)
                raise _session_ended()
            return new_token

        return guarded

    async def _refresh_user_token(self, refresh_token: str | None) -> TokenData:
        return await self._refresh_with(
            reject_dead_token=True, grant_type="refresh_token", refresh_token=refresh_token
        )

    async def _refresh_client_token(self, _refresh_token: str | None) -> TokenData:
        return await self._refresh_with(reject_dead_token=False, grant_type="client_credentials")

    async def _refresh_with(self, reject_dead_token: bool, **form: Any) -> TokenData:
        result = _to_token_result(
            await _invoke(lambda: self._grant_token_only(form), GRANT_ENDPOINT),
            _token_mapper.from_grant,
            GRANT_ENDPOINT,
        )
        if result.is_ok():
            self._sync_server_time_after_refresh()
            return result.ok
        error = result.err
        response = error.response()
        if reject_dead_token and response is not None and response.status_code in _REJECTED_REFRESH_STATUSES:
            # Tells the credential manager to drop the session instead of retrying.
            raise RefreshTokenRejected(error.message())
        raise AccelByteError(error)

    def _sync_server_time_after_refresh(self) -> None:
        """Same server-time sync as a login (section 20; Swappable-Interfaces section 9). Best effort: never fails the refresh."""
        try:
            sync_time = getattr(self._sdk, "sync_server_time_in_background", None)
            if callable(sync_time):
                sync_time()  # fire-and-forget
        except Exception as e:
            self._sdk.debugger.warn(f"server time sync after refresh failed: {e!r}")


def _fingerprint(kind: str, form: dict[str, Any], client: tuple[str | None, str | None] = (None, None)) -> str:
    """Identity of a login (grant + arguments + configured client), without keeping the secrets around."""
    return hashlib.sha256(repr((kind, sorted(form.items()), client)).encode()).hexdigest()


def _is_cancelling() -> bool:
    task = asyncio.current_task()
    return task is not None and task.cancelling() > 0


def _to_token_result(
    result: Result[Any], mapper: Callable[[Any], TokenData], endpoint: str
) -> Result[TokenData]:
    if result.is_err():
        return Result.failure(result.err)
    token = mapper(result.ok) if result.ok is not None else None
    if token is None or not token.access_token or not token.access_token.strip():
        return Result.failure(_error(ErrorKind.AUTH_ERROR, NO_ACCESS_TOKEN_MESSAGE, endpoint))
    return Result.success(token)


async def _invoke(call: Callable[[], Awaitable[Result[T]]], endpoint: str) -> Result[T]:
    """Runs a generated call, turning a raised exception into a failed Result."""
    try:
        return await call()
    except Exception as e:
        return Result.failure(_error(ErrorKind.UNKNOWN, str(e), endpoint, cause=e))


def _error(kind: ErrorKind, message: str, endpoint: str, cause: Exception | None = None) -> ErrorContext:
    return ErrorContext(kind, message, request=RequestInfo(method="POST", url=endpoint), cause=cause)


def _session_ended() -> AccelByteError:
    return AccelByteError(_error(ErrorKind.AUTH_ERROR, SESSION_ENDED_MESSAGE, GRANT_ENDPOINT))
