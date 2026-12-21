# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import uuid
from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType
from accelbyte_sdk.core.types.enums import LogLevel


@dataclass(frozen=True)
class HttpOptions:
    timeout: float = 60.0
    connect_timeout: float = 10.0


@dataclass(frozen=True)
class RetryOptions:
    max: int = 3
    base_delay: float = 1.0
    max_delay: float = 30.0
    jitter: float = 0.25


@dataclass(frozen=True)
class CacheOptions:
    enabled: bool = False
    max_entries: int = 512


@dataclass(frozen=True)
class WebSocketOptions:
    ping_interval: int = 4000
    #: Reconnect attempts before giving up (Settings-Spec ``ws_reconnect_max_attempts``). Must be >= 1.
    reconnect_max: int = 10
    #: Seconds spent reconnecting before giving up (``ws_reconnect_total_timeout_secs``). Must be >= 1.
    reconnect_total_timeout: int = 60
    backoff_base: int = 1000
    backoff_cap: int = 30000
    massive_outage_threshold: int = 30


@dataclass(frozen=True)
class TokenRefreshOptions:
    threshold: float = 0.8
    max_retries: int = 10
    base_delay: float = 30.0
    max_delay: float = 3600.0


@dataclass(frozen=True)
class LogOptions:
    level: LogLevel = LogLevel.WARN
    http_body: bool = False
    #: Extra body keys to mask in logs, added to the built-in list (Settings-Spec ``log_redact_keys``).
    redact_keys: tuple[str, ...] = ()


@dataclass(frozen=True)
class SdkOptions:
    http: HttpOptions = field(default_factory=HttpOptions)
    retry: RetryOptions = field(default_factory=RetryOptions)
    cache: CacheOptions = field(default_factory=CacheOptions)
    ws: WebSocketOptions = field(default_factory=WebSocketOptions)
    token_refresh: TokenRefreshOptions = field(default_factory=TokenRefreshOptions)
    logging: LogOptions = field(default_factory=LogOptions)
    trace_id_enabled: bool = True
    trace_id_version: str = "1"
    flight_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    flags: Mapping[str, bool] = field(default_factory=dict)
    #: DS id registered with DSM; used by the managed watchdog (Settings-Spec ``ds_id``).
    ds_id: str = ""
    #: Watchdog heartbeat interval in seconds (Settings-Spec ``ams_heartbeat_interval_secs``).
    ams_heartbeat_interval_secs: int = 15

    def __post_init__(self) -> None:
        # Read-only view so the frozen guarantee extends to flags.
        object.__setattr__(self, "flags", MappingProxyType(dict(self.flags)))
