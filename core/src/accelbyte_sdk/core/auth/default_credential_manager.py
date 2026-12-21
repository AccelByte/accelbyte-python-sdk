# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
import asyncio
from collections.abc import Callable, Awaitable
from datetime import datetime, timedelta, timezone
from accelbyte_sdk.core.auth.errors import RefreshTokenRejected
from accelbyte_sdk.core.interfaces.credential_manager import CredentialManager
from accelbyte_sdk.core.interfaces.token_storage import TokenStorage
from accelbyte_sdk.core.interfaces.scheduler import Scheduler, SchedulerHandle
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.types.token_data import TokenData, StoredTokenData
from accelbyte_sdk.core.auth.token_cipher import decode_refresh_token, encode_refresh_token
from accelbyte_sdk.core.auth.default_device_id_provider import DefaultDeviceIdProvider
from accelbyte_sdk.core.interfaces.device_id_provider import DeviceIdProvider
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.sdk_options import TokenRefreshOptions


class DefaultCredentialManager(CredentialManager):
    _REFRESH_THRESHOLD = 0.8
    _BACKOFF_BASE = 30.0
    _BACKOFF_CAP = 3600.0          # ceiling on each individual retry delay
    _BACKOFF_MAX_RETRIES = 10
    _COOLDOWN_AFTER_EXHAUSTION = 3600.0   # how long interactive callers are gated after proactive exhaustion
    _NEXT_ATTEMPT_AFTER_EXHAUSTION = 3600.0  # delay before proactive retry resumes after exhaustion
    # Used when IAM omits refresh_expires_in — conservative 30-day default.
    _DEFAULT_REFRESH_TOKEN_TTL = 30 * 24 * 3600

    def __init__(
        self,
        token_storage: TokenStorage,
        scheduler: Scheduler,
        debugger: Debugger,
        token_refresh: TokenRefreshOptions | None = None,
        device_id_provider: DeviceIdProvider | None = None,
    ) -> None:
        # Settings-Spec section 7 (token_refresh_*); the class constants are the defaults.
        if token_refresh is not None:
            self._REFRESH_THRESHOLD = token_refresh.threshold
            self._BACKOFF_BASE = token_refresh.base_delay
            self._BACKOFF_CAP = token_refresh.max_delay
            self._BACKOFF_MAX_RETRIES = token_refresh.max_retries
        self._storage = token_storage
        self._device_ids: DeviceIdProvider = device_id_provider or DefaultDeviceIdProvider()
        self._scheduler = scheduler
        self._debugger = debugger
        self._token: TokenData | None = None
        # _state_lock: guards token state (_token, _refresh_cooldown_until,
        #   _refresh_handle, listeners, storage writes). Public mutators
        #   (store_token, clear_token) hold ONLY this lock, so they are safe
        #   to call from inside refresh_fn without deadlocking.
        self._state_lock = asyncio.Lock()
        # _refresh_lock: serialises refresh attempts (get_valid_token,
        #   on_bearer_rejected, _proactive_refresh). Held while refresh_fn
        #   executes. Never acquired while _state_lock is held.
        self._refresh_lock = asyncio.Lock()
        self._refresh_fn: Callable[[str | None], Awaitable[TokenData]] | None = None
        self._listeners: dict[str, Callable[[TokenData | None], None]] = {}
        self._refresh_handle: SchedulerHandle | None = None
        # Tracks the asyncio Task running _proactive_refresh so close() can cancel
        # it even after _refresh_handle is cleared at the start of the loop.
        self._refresh_task: asyncio.Task | None = None
        # Set by _proactive_refresh after exhausting retries; interactive callers
        # short-circuit to failure until the proactive path resets it.
        self._refresh_cooldown_until: datetime | None = None
        # Bumped by clear_token(). A refresh that started under an older generation
        # is stale: its result is discarded instead of stored.
        self._generation = 0

    def _is_valid(self) -> bool:
        if self._token is None:
            return False
        elapsed = (datetime.now(timezone.utc) - self._token.issued_at).total_seconds()
        return elapsed < self._token.expires_in * self._REFRESH_THRESHOLD

    def _in_cooldown(self) -> bool:
        if self._refresh_cooldown_until is None:
            return False
        return datetime.now(timezone.utc) < self._refresh_cooldown_until

    async def _do_refresh(self, refresh_token: str | None = None) -> TokenData:
        """Call refresh_fn and return the new token. Must be called under _refresh_lock.

        Does NOT store the token — callers must call store_token() afterwards so
        that store_token() runs outside _refresh_lock (avoiding re-entry deadlock
        when refresh_fn itself calls store_token()).
        """
        assert self._refresh_fn is not None
        return await self._refresh_fn(refresh_token)

    async def _drop_rejected_session(self, e: RefreshTokenRejected) -> None:
        """IAM rejected the grant: the refresh token is dead. Acquires _state_lock.

        No cooldown is set, so the next get_valid_token() goes straight to a
        fresh grant via refresh_fn(None).
        """
        async with self._state_lock:
            self._debugger.warn(f"refresh token rejected; session dropped: {e}")
            self._token = None
            self._refresh_cooldown_until = None
            if self._refresh_handle is not None:
                self._refresh_handle.cancel()
                self._refresh_handle = None
            try:
                await self._storage.delete("refresh_token")
            except Exception as se:
                self._debugger.warn(f"failed to delete rejected refresh token: {se}")
            for fn in list(self._listeners.values()):
                try:
                    fn(None)
                except Exception as le:
                    self._debugger.warn(f"token listener raised: {le}")

    def _current_refresh_token(self) -> str | None:
        """Return the refresh token from the currently-held token, if any."""
        return self._token.refresh_token if self._token else None

    def has_token(self) -> bool:
        """Whether any token is stored, even an expired or unrefreshable one. Never refreshes."""
        return self._token is not None

    async def get_valid_token(self) -> Result[str]:
        if self._is_valid():
            return Result.success(self._token.access_token)  # type: ignore[union-attr]
        if self._in_cooldown():
            return Result.failure(ErrorContext(
                kind=ErrorKind.AUTH_ERROR,
                message="token refresh in cooldown after repeated failures; retry later",
            ))
        async with self._refresh_lock:
            if self._is_valid():
                return Result.success(self._token.access_token)  # type: ignore[union-attr]
            if self._in_cooldown():
                return Result.failure(ErrorContext(
                    kind=ErrorKind.AUTH_ERROR,
                    message="token refresh in cooldown after repeated failures; retry later",
                ))
            if self._refresh_fn is None:
                return Result.failure(ErrorContext(kind=ErrorKind.AUTH_ERROR, message="no refresh function set and no valid token"))
            refresh_token = self._current_refresh_token()
            generation = self._generation
            try:
                token = await self._do_refresh(refresh_token)
                if not await self._store_if_current(token, generation):
                    return Result.failure(ErrorContext(
                        kind=ErrorKind.AUTH_ERROR, message="token cleared during refresh",
                    ))
                return Result.success(token.access_token)
            except RefreshTokenRejected as e:
                await self._drop_rejected_session(e)
                return Result.failure(ErrorContext(kind=ErrorKind.AUTH_ERROR, message=str(e), cause=e))
            except Exception as e:
                return Result.failure(ErrorContext(kind=ErrorKind.AUTH_ERROR, message=str(e), cause=e))

    async def _store_token_locked(self, token: TokenData) -> None:
        """Store token and notify listeners. Must be called under _state_lock."""
        self._token = token
        self._refresh_cooldown_until = None
        if self._refresh_handle is not None:
            self._refresh_handle.cancel()
        refresh_delay = token.expires_in * self._REFRESH_THRESHOLD
        self._refresh_handle = self._scheduler.schedule_once(refresh_delay, self._proactive_refresh)
        for fn in list(self._listeners.values()):
            try:
                fn(token)
            except Exception as e:
                self._debugger.warn(f"token listener raised: {e}")
        if token.refresh_token:
            ttl = token.refresh_expires_in if token.refresh_expires_in else self._DEFAULT_REFRESH_TOKEN_TTL
            expires_at = token.issued_at + timedelta(seconds=ttl)
            try:
                await self._storage.save(
                    "refresh_token",
                    StoredTokenData(
                        encoded_refresh_token=encode_refresh_token(token.refresh_token, self._device_ids.get_device_id()),
                        expires_at=expires_at,
                    ),
                )
            except Exception as e:
                self._debugger.warn(f"failed to persist refresh token: {e}")

    async def store_token(self, token: TokenData) -> None:
        async with self._state_lock:
            await self._store_token_locked(token)

    async def _store_if_current(self, token: TokenData, generation: int) -> bool:
        """Store a refreshed token unless clear_token() ran since the refresh began."""
        async with self._state_lock:
            if generation != self._generation:
                self._debugger.warn("token refresh result discarded: token was cleared during refresh")
                return False
            await self._store_token_locked(token)
            return True

    async def clear_token(self) -> None:
        async with self._state_lock:
            self._generation += 1
            self._token = None
            self._refresh_cooldown_until = None
            if self._refresh_handle is not None:
                self._refresh_handle.cancel()
                self._refresh_handle = None
            # Stop an in-flight proactive refresh (and its backoff sleep).
            task = self._refresh_task
            if task is not None and not task.done() and task is not asyncio.current_task():
                task.cancel()
            for fn in list(self._listeners.values()):
                try:
                    fn(None)
                except Exception as e:
                    self._debugger.warn(f"token listener raised: {e}")

    async def on_bearer_rejected(self, rejected_token: str | None = None) -> None:
        async with self._refresh_lock:
            if self._in_cooldown():
                return
            # Skip if the current token is already different — another concurrent
            # caller already refreshed it in response to the same 401.
            if rejected_token is not None and (
                self._token is None or self._token.access_token != rejected_token
            ):
                return
            if self._refresh_fn is not None:
                refresh_token = self._current_refresh_token()
                generation = self._generation
                try:
                    token = await self._do_refresh(refresh_token)
                    await self._store_if_current(token, generation)
                except RefreshTokenRejected as e:
                    await self._drop_rejected_session(e)
                except Exception as e:
                    self._debugger.warn(f"on_bearer_rejected refresh failed: {e}")

    async def load_stored_refresh_token(self) -> str | None:
        """Return the persisted refresh token in plaintext, or None if there is no usable one.

        An expired or undecodable entry (invalid Base64, written on another device) is
        deleted: that is a fresh login, not an error. Needs no refresh function, so a
        login wrapper can use it before any login has installed one.
        """
        stored = await self._storage.load("refresh_token")
        if stored is None:
            return None
        if datetime.now(timezone.utc) >= stored.expires_at:
            await self._storage.delete("refresh_token")
            return None
        refresh_token = decode_refresh_token(stored.encoded_refresh_token, self._device_ids.get_device_id())
        if not refresh_token:
            await self._storage.delete("refresh_token")
            return None
        return refresh_token

    async def restore(self) -> None:
        """Bootstrap: load a persisted refresh token and exchange it for a fresh session.

        Call once at SDK startup before any get_valid_token() calls. No-op if
        storage returns nothing, the stored token is expired, or no refresh_fn
        is set. The persisted refresh token string is passed explicitly to
        refresh_fn so it can perform a refresh-token grant rather than a fresh
        client-credentials or password grant.
        """
        if self._refresh_fn is None:
            return
        refresh_token = await self.load_stored_refresh_token()
        if not refresh_token:
            return
        async with self._refresh_lock:
            if self._is_valid():
                return
            generation = self._generation
            try:
                token = await self._do_refresh(refresh_token=refresh_token)
                await self._store_if_current(token, generation)
            except RefreshTokenRejected as e:
                await self._drop_rejected_session(e)
            except Exception as e:
                self._debugger.warn(f"restore() refresh failed: {e}")

    async def close(self) -> None:
        async with self._state_lock:
            if self._refresh_handle is not None:
                self._refresh_handle.cancel()
                self._refresh_handle = None
            if self._refresh_task is not None and not self._refresh_task.done():
                self._refresh_task.cancel()
                self._refresh_task = None

    def set_refresh_fn(self, fn: Callable[[str | None], Awaitable[TokenData]]) -> None:
        self._refresh_fn = fn

    def add_token_listener(self, listener_id: str, fn: Callable[[TokenData | None], None]) -> None:
        self._listeners[listener_id] = fn

    def remove_token_listener(self, listener_id: str) -> None:
        self._listeners.pop(listener_id, None)

    async def _proactive_refresh(self) -> None:
        if self._refresh_fn is None:
            return
        # Clear handle before store_token runs so store_token doesn't cancel this task.
        # Track the running task directly so close() can cancel it even after handle is gone.
        self._refresh_handle = None
        self._refresh_task = asyncio.current_task()
        # attempt counts the retries already spent: the first try is not a retry, so there are
        # _BACKOFF_MAX_RETRIES retries after it (1 + max_retries attempts in total).
        attempt = 0
        try:
            while True:
                try:
                    async with self._refresh_lock:
                        if self._is_valid():
                            return
                        refresh_token = self._current_refresh_token()
                        generation = self._generation
                        # _do_refresh calls refresh_fn outside _state_lock, so
                        # refresh_fn may safely call store_token() without deadlocking.
                        try:
                            token = await self._do_refresh(refresh_token)
                        except RefreshTokenRejected as e:
                            # Terminal: retrying a dead refresh token only burns hours of backoff.
                            await self._drop_rejected_session(e)
                            return
                    # store_token acquires _state_lock independently — safe because
                    # _refresh_lock is released above before we get here.
                    await self._store_if_current(token, generation)
                    return
                except Exception as e:
                    if attempt >= self._BACKOFF_MAX_RETRIES:
                        # Last try failed and no retries are left: go straight to exhaustion, no sleep.
                        break
                    delay = min(self._BACKOFF_CAP, self._BACKOFF_BASE * (2 ** attempt))
                    self._debugger.warn(f"proactive refresh attempt {attempt} failed: {e}; retry in {delay}s")
                    await asyncio.sleep(delay)
                    attempt += 1
            # Exhausted — check under _state_lock in case an interactive caller stored
            # a valid token between the last failed attempt and this cleanup running.
            async with self._state_lock:
                if self._is_valid():
                    return
                self._debugger.warn("proactive refresh exhausted max retries")
                self._token = None
                self._refresh_cooldown_until = datetime.now(timezone.utc) + timedelta(seconds=self._COOLDOWN_AFTER_EXHAUSTION)
                for fn in list(self._listeners.values()):
                    try:
                        fn(None)
                    except Exception as e:
                        self._debugger.warn(f"token listener raised: {e}")
            # Schedule one more attempt after cooldown expires.
            self._refresh_handle = self._scheduler.schedule_once(self._NEXT_ATTEMPT_AFTER_EXHAUSTION, self._proactive_refresh)
        finally:
            self._refresh_task = None
