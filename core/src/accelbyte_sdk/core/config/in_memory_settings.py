# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import dataclasses
import json
from collections.abc import Callable
from urllib.parse import urlsplit
from accelbyte_sdk.core.config.url_security import check_service_url, url_scheme
from accelbyte_sdk.core.interfaces import ConfigProvider
from accelbyte_sdk.core.types.enums import ErrorKind, LogLevel
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import AccelByteError
from accelbyte_sdk.core.version import sdk_version
from accelbyte_sdk.core.types.sdk_options import (
    CacheOptions,
    HttpOptions,
    LogOptions,
    RetryOptions,
    SdkOptions,
    TokenRefreshOptions,
    WebSocketOptions,
)

# Flat keyword (as used in JSON config files) -> (SdkOptions group, field).
# A group of None means the field lives directly on SdkOptions.
_FLAT_OPTIONS: dict[str, tuple[str | None, str]] = {
    "timeout": ("http", "timeout"),
    "connect_timeout": ("http", "connect_timeout"),
    "retry_max": ("retry", "max"),
    "retry_base_delay": ("retry", "base_delay"),
    "retry_max_delay": ("retry", "max_delay"),
    "jitter": ("retry", "jitter"),
    "cache_enabled": ("cache", "enabled"),
    "cache_max_entries": ("cache", "max_entries"),
    "ws_ping_interval": ("ws", "ping_interval"),
    "ws_reconnect_max": ("ws", "reconnect_max"),
    "ws_reconnect_total_timeout": ("ws", "reconnect_total_timeout"),
    "ws_backoff_base": ("ws", "backoff_base"),
    "ws_backoff_cap": ("ws", "backoff_cap"),
    "ws_massive_outage_threshold": ("ws", "massive_outage_threshold"),
    "token_refresh_threshold": ("token_refresh", "threshold"),
    "token_refresh_max_retries": ("token_refresh", "max_retries"),
    "token_refresh_base_delay": ("token_refresh", "base_delay"),
    "token_refresh_max_delay": ("token_refresh", "max_delay"),
    "log_level": ("logging", "level"),
    "log_http_body": ("logging", "http_body"),
    "log_redact_keys": ("logging", "redact_keys"),
    "trace_id_enabled": (None, "trace_id_enabled"),
    "trace_id_version": (None, "trace_id_version"),
    "flight_id": (None, "flight_id"),
    "flags": (None, "flags"),
    "ds_id": (None, "ds_id"),
    "ams_heartbeat_interval_secs": (None, "ams_heartbeat_interval_secs"),
}

_GROUPS: dict[str, type] = {
    "http": HttpOptions,
    "retry": RetryOptions,
    "cache": CacheOptions,
    "ws": WebSocketOptions,
    "token_refresh": TokenRefreshOptions,
    "logging": LogOptions,
}


# Settings-Spec on-disk keys -> (flat keyword above, divisor applied to the value).
# The spec expresses durations as integer ms / secs; SdkOptions stores seconds
# for HTTP / token refresh and ms for the WS keys, so the divisor converts.
SPEC_KEYS: dict[str, tuple[str, float]] = {
    "http_timeout_secs": ("timeout", 1),
    "http_connect_timeout_secs": ("connect_timeout", 1),
    "http_retry_max": ("retry_max", 1),
    "http_retry_base_delay_ms": ("retry_base_delay", 1000),
    "http_retry_max_delay_ms": ("retry_max_delay", 1000),
    "http_retry_jitter_factor": ("jitter", 1),
    "trace_id_version": ("trace_id_version", 1),
    "http_enable_cache": ("cache_enabled", 1),
    "http_cache_max_entries": ("cache_max_entries", 1),
    "http_enable_body_logging": ("log_http_body", 1),
    "ws_ping_interval_ms": ("ws_ping_interval", 1),
    "ws_reconnect_max_attempts": ("ws_reconnect_max", 1),
    "ws_reconnect_total_timeout_secs": ("ws_reconnect_total_timeout", 1),
    "ws_reconnect_base_delay_ms": ("ws_backoff_base", 1),
    "ws_reconnect_max_delay_ms": ("ws_backoff_cap", 1),
    "ws_massive_outage_threshold_secs": ("ws_massive_outage_threshold", 1),
    "token_refresh_base_delay_ms": ("token_refresh_base_delay", 1000),
    "token_refresh_max_delay_ms": ("token_refresh_max_delay", 1000),
    "ds_id": ("ds_id", 1),
    "ams_heartbeat_interval_secs": ("ams_heartbeat_interval_secs", 1),
}

# Identity / app keys accepted on every config source.
IDENTITY_KEYS = (
    "base_url", "client_id", "client_secret", "namespace", "publisher_namespace",
    "redirect_uri", "app_name", "app_version", "game_client_version", "environment",
)


def known_setting_keys() -> set[str]:
    """Every key a config source (JSON, env, CLI) may carry. Others are ignored."""
    return set(IDENTITY_KEYS) | set(_FLAT_OPTIONS) | set(SPEC_KEYS) | {"service_urls"}


_LOG_LEVEL_NAMES = {
    "verbose": LogLevel.TRACE, "trace": LogLevel.TRACE, "debug": LogLevel.DEBUG,
    "info": LogLevel.INFO, "warning": LogLevel.WARN, "warn": LogLevel.WARN,
    "error": LogLevel.ERROR, "off": LogLevel.OFF,
}


def _config_error(message: str) -> AccelByteError:
    return AccelByteError(ErrorContext(ErrorKind.CONFIG_ERROR, message))


def _parse_log_level(value: LogLevel | str) -> LogLevel:
    if isinstance(value, LogLevel):
        return value
    level = _LOG_LEVEL_NAMES.get(str(value).strip().lower())
    if level is None:
        raise _config_error(
            "ConfigError: log_level must be one of: Verbose, Debug, Info, Warning, Error, Off"
        )
    return level


def _flat_types() -> dict[str, type]:
    types: dict[str, type] = {}
    for key, (group, name) in _FLAT_OPTIONS.items():
        owner = SdkOptions if group is None else _GROUPS[group]
        for f in dataclasses.fields(owner):
            if f.name == name:
                types[key] = f.type  # type: ignore[assignment]
    return types


def _to_bool(key: str, value: object) -> bool:
    if isinstance(value, bool):
        return value
    lowered = str(value).strip().lower()
    if lowered in ("1", "true", "yes", "on"):
        return True
    if lowered in ("0", "false", "no", "off", ""):
        return False
    raise _config_error(f"ConfigError: {key} has invalid value {value!r}")


def _parse_flags(value: str) -> dict[str, bool]:
    """``AB_FLAGS`` string: a JSON object, or ``k=v,k2=v2`` (a bare ``k`` means true)."""
    text = value.strip()
    if not text:
        return {}
    if text.startswith("{"):
        try:
            parsed = json.loads(text)
        except ValueError:
            raise _config_error(f"ConfigError: flags has invalid JSON {value!r}") from None
        if not isinstance(parsed, dict):
            raise _config_error(f"ConfigError: flags has invalid value {value!r}")
        return {str(k): _to_bool("flags", v) for k, v in parsed.items()}
    flags: dict[str, bool] = {}
    for part in text.split(","):
        name, sep, raw = part.partition("=")
        name = name.strip()
        if not name:
            continue
        flags[name] = _to_bool("flags", raw) if sep else True
    return flags


def _parse_redact_keys(value: object) -> tuple[str, ...]:
    """``log_redact_keys``: a JSON array, or a comma-separated string (env var / CLI)."""
    if isinstance(value, str):
        items: list[object] = value.split(",")
    elif isinstance(value, (list, tuple)):
        items = list(value)
    else:
        raise _config_error("ConfigError: log_redact_keys must be a list of strings")
    keys: list[str] = []
    for item in items:
        if not isinstance(item, str):
            raise _config_error("ConfigError: log_redact_keys must be a list of strings")
        name = item.strip()
        if name:
            keys.append(name)
    return tuple(keys)


def _coerce(key: str, value: object, expected: type | None) -> object:
    """Env vars and CLI args arrive as strings; convert to the option's type."""
    if key == "flags" and isinstance(value, str):
        return _parse_flags(value)
    if key == "log_redact_keys":
        return _parse_redact_keys(value)
    if not isinstance(value, str) or expected is None or key in ("log_level", "flight_id"):
        return value
    try:
        if expected is bool:
            lowered = value.strip().lower()
            if lowered in ("1", "true", "yes", "on"):
                return True
            if lowered in ("0", "false", "no", "off", ""):
                return False
            raise ValueError(value)
        if expected is int:
            return int(float(value))
        if expected is float:
            return float(value)
    except ValueError:
        raise _config_error(f"ConfigError: {key} has invalid value {value!r}") from None
    return value


def _options_from_flat(flat: dict[str, object]) -> SdkOptions:
    top: dict[str, object] = {}
    grouped: dict[str, dict[str, object]] = {name: {} for name in _GROUPS}
    types = _flat_types()
    for key, value in flat.items():
        group, name = _FLAT_OPTIONS[key]
        value = _coerce(key, value, types.get(key))
        if key == "log_level":
            value = _parse_log_level(value)  # type: ignore[arg-type]
        (top if group is None else grouped[group])[name] = value
    return SdkOptions(
        **{name: cls(**grouped[name]) for name, cls in _GROUPS.items()},
        **top,
    )


class InMemorySettings(ConfigProvider):
    """Base config provider.

    Behaviour settings can be given either as a typed ``options=SdkOptions(...)``
    or as flat keywords (``timeout=30``, ``retry_max=5``, ...) matching the JSON
    config file keys, but not both. Unset flat keywords take the SdkOptions default.
    """

    def __init__(
        self,
        *,
        base_url: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        namespace: str | None = None,
        publisher_namespace: str | None = None,
        redirect_uri: str | None = "",
        app_name: str = "UnknownApp",
        app_version: str = "0.0.0",
        game_client_version: str | None = None,
        environment: str = "default",
        service_urls: dict[str, str] | None = None,
        options: SdkOptions | None = None,
        timeout: float | None = None,
        connect_timeout: float | None = None,
        retry_max: int | None = None,
        retry_base_delay: float | None = None,
        retry_max_delay: float | None = None,
        jitter: float | None = None,
        cache_enabled: bool | None = None,
        cache_max_entries: int | None = None,
        ws_ping_interval: int | None = None,
        ws_reconnect_max: int | None = None,
        ws_reconnect_total_timeout: int | None = None,
        ws_backoff_base: int | None = None,
        ws_backoff_cap: int | None = None,
        ws_massive_outage_threshold: int | None = None,
        token_refresh_threshold: float | None = None,
        token_refresh_max_retries: int | None = None,
        token_refresh_base_delay: float | None = None,
        token_refresh_max_delay: float | None = None,
        trace_id_enabled: bool | None = None,
        trace_id_version: str | None = None,
        flight_id: str | None = None,
        log_level: LogLevel | str | None = None,
        log_http_body: bool | None = None,
        log_redact_keys: list[str] | str | None = None,
        flags: dict[str, bool] | None = None,
        ds_id: str | None = None,
        ams_heartbeat_interval_secs: int | None = None,
        **unknown,
    ) -> None:
        # Settings-Spec: unknown keys are ignored (forward-compat). Spec-named
        # keys (http_timeout_secs, ws_ping_interval_ms, ...) map onto the flat
        # keywords; an explicitly given flat keyword wins over its spec alias.
        spec_values: dict[str, object] = {}
        for spec_key, (flat_key, divisor) in SPEC_KEYS.items():
            if unknown.get(spec_key) is not None:
                value = unknown[spec_key]
                if divisor != 1:
                    value = _coerce(spec_key, value, float)
                    value = value / divisor  # type: ignore[operator]
                spec_values[flat_key] = value

        # client_secret may be empty: public clients have no secret (Porting guide, WithClientSecret).
        client_secret = client_secret or ""
        for key, value in (("base_url", base_url), ("client_id", client_id)):
            if not value:
                raise _config_error(f"ConfigError: {key} is required")
        # base_url: absolute https://; plain http is the insecure-scheme error for any host.
        base_scheme = url_scheme(base_url)  # type: ignore[arg-type]
        base_host = urlsplit(base_url).hostname  # type: ignore[arg-type]
        if base_scheme:
            check_service_url(base_url)  # type: ignore[arg-type]
        if not (base_scheme == "https" and base_host):
            raise _config_error("ConfigError: base_url must be an absolute https:// URL")
        for override in (service_urls or {}).values():
            if override:
                check_service_url(override)
        namespace = namespace or ""

        flat_values: dict[str, object] = {
            "timeout": timeout,
            "connect_timeout": connect_timeout,
            "retry_max": retry_max,
            "retry_base_delay": retry_base_delay,
            "retry_max_delay": retry_max_delay,
            "jitter": jitter,
            "cache_enabled": cache_enabled,
            "cache_max_entries": cache_max_entries,
            "ws_ping_interval": ws_ping_interval,
            "ws_reconnect_max": ws_reconnect_max,
            "ws_reconnect_total_timeout": ws_reconnect_total_timeout,
            "ws_backoff_base": ws_backoff_base,
            "ws_backoff_cap": ws_backoff_cap,
            "ws_massive_outage_threshold": ws_massive_outage_threshold,
            "token_refresh_threshold": token_refresh_threshold,
            "token_refresh_max_retries": token_refresh_max_retries,
            "token_refresh_base_delay": token_refresh_base_delay,
            "token_refresh_max_delay": token_refresh_max_delay,
            "trace_id_enabled": trace_id_enabled,
            "trace_id_version": trace_id_version,
            "flight_id": flight_id,
            "log_level": log_level,
            "log_http_body": log_http_body,
            "log_redact_keys": log_redact_keys,
            "flags": flags,
            "ds_id": ds_id,
            "ams_heartbeat_interval_secs": ams_heartbeat_interval_secs,
        }
        for k, v in spec_values.items():
            if flat_values.get(k) is None:
                flat_values[k] = v
        flat = {k: v for k, v in flat_values.items() if v is not None}
        if options is not None and flat:
            raise _config_error(
                "Pass either options=SdkOptions(...) or flat option keywords, not both "
                f"(got {', '.join(sorted(flat))})"
            )

        self._base_url = base_url
        self._client_id = client_id
        self._client_secret = client_secret
        self._namespace = namespace
        self._publisher_namespace = publisher_namespace or namespace
        self._redirect_uri = redirect_uri or ""
        self._app_name = app_name
        self._app_version = app_version
        self._game_client_version = game_client_version
        self._environment = environment
        self._service_urls: dict[str, str] = service_urls or {}
        self._sdk_version = sdk_version()
        self._options = options if options is not None else _options_from_flat(flat)
        if not 0 < self._options.token_refresh.threshold < 1:
            raise _config_error("ConfigError: token_refresh_threshold must be between 0 and 1")
        # Reconnect limits must be at least 1: 0 or less is a config error.
        if self._options.ws.reconnect_max < 1:
            raise _config_error("ConfigError: ws_reconnect_max_attempts must be at least 1")
        if self._options.ws.reconnect_total_timeout < 1:
            raise _config_error("ConfigError: ws_reconnect_total_timeout_secs must be at least 1")
        # Base delays must be positive: 0 or less would retry or reconnect with no wait.
        for name, value in (
            ("ws_reconnect_base_delay_ms", self._options.ws.backoff_base),
            ("http_retry_base_delay_ms", self._options.retry.base_delay),
            ("token_refresh_base_delay_ms", self._options.token_refresh.base_delay),
        ):
            if value <= 0:
                raise _config_error(f"ConfigError: {name} must be greater than 0")
        self._listeners: dict[str, Callable[[str], None]] = {}
        # Set by build_from_json: rebuilds the settings for another environment slot.
        self._slot_resolver: Callable[[str], "InMemorySettings"] | None = None

    def base_url(self) -> str:
        return self._base_url  # type: ignore[return-value]

    def client_id(self) -> str:
        return self._client_id  # type: ignore[return-value]

    def client_secret(self) -> str:
        return self._client_secret  # type: ignore[return-value]

    def namespace(self) -> str:
        return self._namespace  # type: ignore[return-value]

    def publisher_namespace(self) -> str:
        return self._publisher_namespace  # type: ignore[return-value]

    def redirect_uri(self) -> str:
        return self._redirect_uri

    def sdk_version(self) -> str:
        return self._sdk_version

    def app_name(self) -> str:
        return self._app_name

    def app_version(self) -> str:
        return self._app_version

    def game_client_version(self) -> str | None:
        return self._game_client_version

    def service_url(self, name: str) -> str | None:
        return self._service_urls.get(name)

    def set_environment(self, env: str) -> None:
        # An explicit call switches the active slot and re-resolves slot-backed values.
        # Resolve first: a failing reload leaves the current settings untouched.
        if self._slot_resolver is not None:
            fresh = self._slot_resolver(env)
            for name, value in vars(fresh).items():
                if name not in ("_listeners", "_slot_resolver"):
                    setattr(self, name, value)
        self._environment = env
        for fn in self._listeners.values():
            fn(env)

    def get_environment(self) -> str:
        return self._environment

    def add_config_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        self._listeners[listener_id] = fn

    def remove_config_listener(self, listener_id: str) -> None:
        self._listeners.pop(listener_id, None)

    def options(self) -> SdkOptions:
        return self._options
