# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations
import asyncio
from accelbyte_sdk.core.interfaces import (
    CacheManager,
    ConfigProvider,
    CredentialManager,
    Debugger,
    DeviceIdProvider,
    HttpClient,
    HttpRetry,
    Scheduler,
    ServerTimeClock,
    TokenStorage,
)
from accelbyte_sdk.core.config.builder import build_config_provider
from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.http.event_firing_http_client import EventFiringHttpClient
from accelbyte_sdk.core.http.log_redaction import LogRedactor
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache
from accelbyte_sdk.core.cache.noop_cache import NoOpCache
from accelbyte_sdk.core.clock.default_server_time_clock import DefaultServerTimeClock
from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler
from accelbyte_sdk.core.auth.in_memory_token_storage import InMemoryTokenStorage
from accelbyte_sdk.core.auth.default_credential_manager import DefaultCredentialManager
from accelbyte_sdk.core.auth.default_device_id_provider import DefaultDeviceIdProvider
from accelbyte_sdk.core.client.service_registry import ServiceRegistry
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.types.namespace_header import NamespaceHeader
from accelbyte_sdk.core.types.flight_id_header import FlightIdHeader


class AccelByteSDK:
    def __init__(
        self,
        *,
        base_url: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        namespace: str | None = None,
        http_client: HttpClient | None = None,
        credential_manager: CredentialManager | None = None,
        config_provider: ConfigProvider | None = None,
        debugger: Debugger | None = None,
        cache: CacheManager | None = None,
        scheduler: Scheduler | None = None,
        token_storage: TokenStorage | None = None,
        device_id_provider: DeviceIdProvider | None = None,
        server_time: ServerTimeClock | None = None,
        retry: HttpRetry | None = None,
        **kwargs,
    ) -> None:
        # A retry policy given here replaces the one built from the http_retry_* settings (also when http_retry_max is 0).
        # None keeps the settings default. A per-request with_retry() replaces it for that request.
        self._retry: HttpRetry | None = retry
        all_kwargs = {"base_url": base_url, "client_id": client_id, "client_secret": client_secret, "namespace": namespace, **kwargs}
        self.config: ConfigProvider = config_provider or build_config_provider(**{k: v for k, v in all_kwargs.items() if v is not None})
        _options = self.config.options()
        self.debugger: Debugger = debugger or ConsoleDebugger(level=_options.logging.level)
        _token_storage: TokenStorage = token_storage or InMemoryTokenStorage()
        self.device_id_provider: DeviceIdProvider = device_id_provider or DefaultDeviceIdProvider(
            publisher_namespace=self.config.publisher_namespace(),
        )
        self._owns_scheduler = scheduler is None
        self._scheduler: Scheduler = scheduler or DefaultScheduler()
        self._owns_credentials = credential_manager is None
        if credential_manager is None:
            self.credentials: CredentialManager = DefaultCredentialManager(
                token_storage=_token_storage, scheduler=self._scheduler, debugger=self.debugger,
                token_refresh=_options.token_refresh,
                device_id_provider=self.device_id_provider,
            )
        else:
            self.credentials = credential_manager
        _cache: CacheManager = cache or (
            InMemoryCache(max_entries=_options.cache.max_entries) if _options.cache.enabled else NoOpCache()
        )
        self._owns_http_client = http_client is None
        _http_options = _options.http
        _inner_http: HttpClient = http_client or DefaultHttpClient(
            timeout=_http_options.timeout,
            connect_timeout=_http_options.connect_timeout,
        )
        self._http_client: HttpClient = EventFiringHttpClient(
            _inner_http, self.debugger, log_bodies=_options.logging.http_body,
            redactor=LogRedactor(_options.logging.redact_keys),
        )
        self._cache = _cache
        self._registry = ServiceRegistry()
        self.server_time: ServerTimeClock = server_time or DefaultServerTimeClock(
            self._http_client, self.config, self.debugger, self._scheduler,
        )
        self._background_tasks: set[asyncio.Task] = set()
        # Runtime value of the Namespace header; the IAM login wrapper keeps it in step with the token.
        self.namespace_header = NamespaceHeader()
        # Runtime override of the x-flight-id header; see set_flight_id().
        self._flight_id_header = FlightIdHeader()

    @property
    def scheduler(self) -> Scheduler:
        return self._scheduler

    def set_flight_id(self, flight_id: str | None) -> None:
        """Replace the ``x-flight-id`` sent on every later request (Core Requirements section 2).

        ``None`` or ``""`` reverts to the configured ``flight_id``. A caller-set header still wins.
        Requests already in flight keep the id they were sent with.
        """
        self._flight_id_header.set(flight_id)

    def sync_server_time_in_background(self) -> None:
        """Fire-and-forget server time sync (called after a successful token grant).

        Needs a running event loop; without one it does nothing. Failures are
        logged by the clock and never raised.
        """
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            return
        clock = self.server_time
        quiet = getattr(clock, "sync_quietly", None)

        async def _run() -> None:
            try:
                if quiet is not None:
                    await quiet()
                else:
                    await clock.sync()
            except Exception as e:  # noqa: BLE001
                self.debugger.warn(f"server time sync failed: {e}")

        task = loop.create_task(_run())
        self._background_tasks.add(task)
        task.add_done_callback(self._background_tasks.discard)

    @classmethod
    async def create(cls, **kwargs) -> "AccelByteSDK":
        sdk = cls(**kwargs)
        await sdk.credentials.restore()
        return sdk

    async def close(self) -> None:
        await self._registry.aclose()
        if self._owns_credentials:
            await self.credentials.close()
        if self._owns_http_client:
            await self._http_client.aclose()
        for task in list(self._background_tasks):
            task.cancel()
        closer = getattr(self.server_time, "close", None)
        if closer is not None:
            closer()
        if self._owns_scheduler:
            await self._scheduler.dispose()

    async def __aenter__(self) -> "AccelByteSDK":
        return self

    async def __aexit__(self, *_) -> None:
        await self.close()

    def add_pre_send_hook(self, hook) -> None:
        """Pre-send hook on every HTTP attempt: ``hook(request) -> HttpRequest | None`` (mutate or replace)."""
        self._http_client.add_pre_send_hook(hook)  # type: ignore[attr-defined]

    def add_post_send_hook(self, hook) -> None:
        """Post-send hook on every HTTP attempt: ``hook(request, result) -> Result | None`` (may replace)."""
        self._http_client.add_post_send_hook(hook)  # type: ignore[attr-defined]

    def raw(self) -> HttpRequestBuilder:
        return HttpRequestBuilder(
            http_client=self._http_client,
            credential_manager=self.credentials,
            config=self.config,
            cache=self._cache,
            debugger=self.debugger,
            namespace_header=self.namespace_header,
            flight_id_header=self._flight_id_header,
            retry=self._retry,
        )

    def service_registry(self) -> ServiceRegistry:
        return self._registry
