# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Settings-Spec conformance: flat files, slot selection, key names/units, validation."""
import json
import sys
from pathlib import Path

import pytest
from accelbyte_sdk.core.config import InMemorySettings, build_config_provider, build_from_json
from accelbyte_sdk.core.types import AccelByteError, ErrorKind, LogLevel

CONFIG = "accelbyte_sdk_config.json"
OAUTH = "accelbyte_sdk_oauth.json"
REQ = dict(base_url="https://b.io", client_id="c", client_secret="s")


def write(path: Path, data) -> None:
    path.write_text(json.dumps(data), encoding="utf-8")


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    cwd = tmp_path / "cwd"
    home = tmp_path / "home"
    cwd.mkdir()
    home.mkdir()
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(Path, "home", staticmethod(lambda: home))
    for name in list(__import__("os").environ):
        if name.startswith("AB_"):
            monkeypatch.delenv(name)
    monkeypatch.setattr(sys, "argv", ["prog"])
    return cwd


def test_flat_file_without_slot_keys_is_default(isolated):
    write(isolated / CONFIG, {"base_url": "https://flat.io"})
    write(isolated / OAUTH, {"client_id": "c", "client_secret": "s"})
    cfg = build_from_json()
    assert cfg.base_url() == "https://flat.io"
    assert cfg.namespace() == ""


def test_namespace_not_required_defaults_empty():
    cfg = InMemorySettings(**REQ)
    assert cfg.namespace() == ""
    assert cfg.publisher_namespace() == ""


@pytest.mark.parametrize("missing", ["base_url", "client_id"])
def test_required_field_messages(missing):
    kwargs = {k: v for k, v in REQ.items() if k != missing}
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**kwargs)
    assert exc.value.context.message() == f"ConfigError: {missing} is required"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_client_secret_may_be_empty_for_public_clients():
    kwargs = {k: v for k, v in REQ.items() if k != "client_secret"}
    assert InMemorySettings(**kwargs).client_secret() == ""
    assert InMemorySettings(**{**REQ, "client_secret": ""}).client_secret() == ""


def test_base_url_must_be_absolute():
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**{**REQ, "base_url": "b.io"})
    assert exc.value.context.message() == "ConfigError: base_url must be an absolute https:// URL"


def test_base_url_https_is_accepted():
    assert InMemorySettings(**REQ).base_url() == "https://b.io"


def test_base_url_plain_http_rejected_for_remote_host():
    plain = "http" + "://" + "b.io"
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**{**REQ, "base_url": plain})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


@pytest.mark.parametrize("host", ["localhost:8080", "127.0.0.1:8080", "[::1]:8080", "iam.internal"])
def test_base_url_plain_http_rejected_for_every_host(host):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**{**REQ, "base_url": "http" + "://" + host})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_base_url_plain_ws_rejected():
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**{**REQ, "base_url": "ws" + "://localhost:8080"})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


def test_service_url_override_plain_http_rejected_for_remote_host():
    plain = "http" + "://" + "iam.internal"
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, service_urls={"iam": plain})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_service_url_override_plain_ws_rejected_for_remote_host():
    plain = "ws" + "://" + "lobby.internal/x"
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, service_urls={"lobby": plain})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


def test_service_url_override_secure_accepted():
    urls = {"iam": "https://iam.internal/", "lobby": "wss://lobby.internal/lobby/"}
    cfg = InMemorySettings(**REQ, service_urls=urls)
    assert cfg.service_url("lobby") == urls["lobby"]


@pytest.mark.parametrize("plain", ["http" + "://127.0.0.1:1234", "ws" + "://localhost:5555/watchdog"])
def test_service_url_override_plain_rejected_for_loopback(plain):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, service_urls={"chat": plain})
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


def test_service_url_override_checked_on_environment_switch(isolated):
    plain = "http" + "://" + "iam.internal"
    write(isolated / CONFIG, {
        "default": REQ,
        "production": {"service_urls": {"iam": plain}},
    })
    cfg = build_config_provider()
    with pytest.raises(AccelByteError) as exc:
        cfg.set_environment("production")
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


def test_reconnect_defaults_are_ten_attempts_and_sixty_seconds():
    ws = InMemorySettings(**REQ).options().ws
    assert (ws.reconnect_max, ws.reconnect_total_timeout) == (10, 60)


@pytest.mark.parametrize("bad", [0, -1])
def test_reconnect_max_attempts_must_be_at_least_one(bad):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, ws_reconnect_max_attempts=bad)
    assert exc.value.context.message() == "ConfigError: ws_reconnect_max_attempts must be at least 1"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


@pytest.mark.parametrize("bad", [0, -1])
def test_reconnect_total_timeout_must_be_at_least_one(bad):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, ws_reconnect_total_timeout_secs=bad)
    assert exc.value.context.message() == "ConfigError: ws_reconnect_total_timeout_secs must be at least 1"


def test_reconnect_minimum_applies_to_typed_options_too():
    from accelbyte_sdk.core.types import SdkOptions, WebSocketOptions
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, options=SdkOptions(ws=WebSocketOptions(reconnect_max=0)))
    assert exc.value.context.message() == "ConfigError: ws_reconnect_max_attempts must be at least 1"


@pytest.mark.parametrize("bad", [0, 1, 1.5, -0.1])
def test_threshold_range(bad):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, token_refresh_threshold=bad)
    assert exc.value.context.message() == "ConfigError: token_refresh_threshold must be between 0 and 1"


@pytest.mark.parametrize("name,level", [
    ("Verbose", LogLevel.TRACE), ("Debug", LogLevel.DEBUG), ("Info", LogLevel.INFO),
    ("Warning", LogLevel.WARN), ("Error", LogLevel.ERROR), ("Off", LogLevel.OFF),
])
def test_spec_log_level_names(name, level):
    assert InMemorySettings(**REQ, log_level=name).options().logging.level is level


def test_spec_key_names_and_units():
    cfg = InMemorySettings(
        **REQ,
        http_timeout_secs=30, http_connect_timeout_secs=5, http_retry_max=7,
        http_retry_base_delay_ms=250, http_retry_max_delay_ms=9000,
        http_retry_jitter_factor=0.1, http_enable_cache=True, http_cache_max_entries=9,
        http_enable_body_logging=True,
        ws_ping_interval_ms=2000, ws_reconnect_max_attempts=4,
        ws_reconnect_total_timeout_secs=60, ws_reconnect_base_delay_ms=500,
        ws_reconnect_max_delay_ms=8000, ws_massive_outage_threshold_secs=120,
        token_refresh_threshold=0.5, token_refresh_max_retries=3,
        token_refresh_base_delay_ms=1500, token_refresh_max_delay_ms=60000,
        trace_id_enabled=False, flight_id="f",
    )
    o = cfg.options()
    assert (o.http.timeout, o.http.connect_timeout) == (30, 5)
    assert (o.retry.max, o.retry.base_delay, o.retry.max_delay, o.retry.jitter) == (7, 0.25, 9.0, 0.1)
    assert (o.cache.enabled, o.cache.max_entries, o.logging.http_body) == (True, 9, True)
    assert (o.ws.ping_interval, o.ws.reconnect_max, o.ws.reconnect_total_timeout) == (2000, 4, 60)
    assert (o.ws.backoff_base, o.ws.backoff_cap, o.ws.massive_outage_threshold) == (500, 8000, 120)
    assert (o.token_refresh.threshold, o.token_refresh.max_retries) == (0.5, 3)
    assert (o.token_refresh.base_delay, o.token_refresh.max_delay) == (1.5, 60.0)
    assert (o.trace_id_enabled, o.flight_id) == (False, "f")


def test_spec_keys_from_json_file(isolated):
    write(isolated / CONFIG, {"default": {**REQ, "http_timeout_secs": 12, "ws_ping_interval_ms": 1000,
                                           "service_urls": {"iam": "https://iam.internal/"}}})
    cfg = build_from_json()
    assert cfg.options().http.timeout == 12
    assert cfg.options().ws.ping_interval == 1000
    assert cfg.service_url("iam") == "https://iam.internal/"


def test_env_var_selects_slot(isolated, monkeypatch):
    write(isolated / CONFIG, {
        "default": {**REQ, "namespace": "d"},
        "production": {"base_url": "https://prod.io"},
    })
    monkeypatch.setenv("AB_ENVIRONMENT", "production")
    cfg = build_config_provider()
    assert cfg.base_url() == "https://prod.io"
    assert cfg.namespace() == "d"
    assert cfg.get_environment() == "production"


def test_cli_arg_selects_slot(isolated, monkeypatch):
    write(isolated / CONFIG, {
        "default": REQ,
        "qa": {"namespace": "qa-ns"},
    })
    monkeypatch.setattr(sys, "argv", ["prog", "-ABenvironment=qa"])
    assert build_config_provider().namespace() == "qa-ns"


def test_env_and_cli_cover_option_keys(isolated, monkeypatch):
    write(isolated / CONFIG, {"default": {**REQ, "http_timeout_secs": 1}})
    monkeypatch.setenv("AB_HTTP_TIMEOUT_SECS", "20")
    monkeypatch.setenv("AB_LOG_LEVEL", "Debug")
    monkeypatch.setenv("AB_HTTP_ENABLE_CACHE", "true")
    monkeypatch.setattr(sys, "argv", ["prog", "-ABwsPingIntervalMs=1234", "-ABhttpTimeoutSecs=30"])
    o = build_config_provider().options()
    assert o.http.timeout == 30  # CLI beats env beats file
    assert o.logging.level is LogLevel.DEBUG
    assert o.cache.enabled is True
    assert o.ws.ping_interval == 1234


def test_explicit_options_object_wins_over_env(isolated, monkeypatch):
    from accelbyte_sdk.core.types import SdkOptions
    monkeypatch.setenv("AB_HTTP_TIMEOUT_SECS", "99")
    given = SdkOptions()
    cfg = build_from_json(**REQ, options=given, _env_overrides={"http_timeout_secs": "99"})
    assert cfg.options() is given


def test_per_platform_oauth_file_preferred(isolated):
    write(isolated / CONFIG, {"base_url": "https://b.io"})
    write(isolated / OAUTH, {"client_id": "generic", "client_secret": "s"})
    write(isolated / "accelbyte_sdk_oauth_steam.json", {"client_id": "steam", "client_secret": "s2"})
    assert build_from_json(oauth_platform="steam").client_id() == "steam"
    assert build_from_json(oauth_platform="epic").client_id() == "generic"
    assert build_from_json().client_id() == "generic"


def test_set_environment_re_resolves_slot_values(isolated):
    write(isolated / CONFIG, {
        "default": {**REQ, "namespace": "d", "http_timeout_secs": 5},
        "production": {"base_url": "https://prod.io", "http_timeout_secs": 9},
    })
    cfg = build_config_provider()
    assert cfg.base_url() == REQ["base_url"]
    seen = []
    cfg.add_config_listener("t", seen.append)
    cfg.set_environment("production")
    assert cfg.get_environment() == "production"
    assert cfg.base_url() == "https://prod.io"
    assert cfg.namespace() == "d"
    assert cfg.options().http.timeout == 9
    assert seen == ["production"]
    cfg.set_environment("default")
    assert cfg.base_url() == REQ["base_url"]


def test_set_environment_overrides_env_var_and_cli(isolated, monkeypatch):
    write(isolated / CONFIG, {
        "default": REQ,
        "qa": {"namespace": "qa-ns"},
        "production": {"namespace": "prod-ns"},
    })
    monkeypatch.setenv("AB_ENVIRONMENT", "qa")
    monkeypatch.setattr(sys, "argv", ["prog", "-ABenvironment=qa"])
    cfg = build_config_provider()
    assert (cfg.get_environment(), cfg.namespace()) == ("qa", "qa-ns")
    cfg.set_environment("production")
    assert (cfg.get_environment(), cfg.namespace()) == ("production", "prod-ns")


def test_set_environment_keeps_env_var_values_above_slot(isolated, monkeypatch):
    write(isolated / CONFIG, {"default": REQ, "production": {"namespace": "prod-ns"}})
    monkeypatch.setenv("AB_NAMESPACE", "from-env")
    cfg = build_config_provider()
    cfg.set_environment("production")
    assert cfg.namespace() == "from-env"


def test_ds_id_and_ams_heartbeat_defaults():
    o = InMemorySettings(**REQ).options()
    assert (o.ds_id, o.ams_heartbeat_interval_secs) == ("", 15)


def test_ds_id_and_ams_heartbeat_spec_keys():
    o = InMemorySettings(**REQ, ds_id="ds_1", ams_heartbeat_interval_secs=5).options()
    assert (o.ds_id, o.ams_heartbeat_interval_secs) == ("ds_1", 5)


def test_ds_id_and_ams_heartbeat_from_file_env_and_cli(isolated, monkeypatch):
    write(isolated / CONFIG, {"default": {**REQ, "ds_id": "from_file", "ams_heartbeat_interval_secs": 7}})
    o = build_config_provider().options()
    assert (o.ds_id, o.ams_heartbeat_interval_secs) == ("from_file", 7)
    monkeypatch.setenv("AB_DS_ID", "from_env")
    monkeypatch.setenv("AB_AMS_HEARTBEAT_INTERVAL_SECS", "9")
    o = build_config_provider().options()
    assert (o.ds_id, o.ams_heartbeat_interval_secs) == ("from_env", 9)
    monkeypatch.setattr(sys, "argv", ["prog", "-ABdsId=from_cli"])
    assert build_config_provider().options().ds_id == "from_cli"


@pytest.mark.parametrize("key", ["ws_backoff_base", "retry_base_delay", "token_refresh_base_delay"])
def test_non_positive_base_delay_is_config_error(key):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**{**REQ, key: 0})
    assert "must be greater than 0" in exc.value.context.message()
