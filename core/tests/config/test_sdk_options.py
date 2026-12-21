# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import dataclasses
import json
import sys
import pytest
from accelbyte_sdk.core.config import (
    CliArgConfigProvider,
    EnvVarConfigProvider,
    InMemorySettings,
    build_config_provider,
    build_from_json,
)
from accelbyte_sdk.core.config.in_memory_settings import _FLAT_OPTIONS
from accelbyte_sdk.core.types import (
    AccelByteError,
    ErrorKind,
    LogLevel,
    RetryOptions,
    SdkOptions,
)

REQUIRED = dict(
    base_url="https://base.io",
    client_id="cid",
    client_secret="csec",
    namespace="ns",
)


def test_defaults_come_from_dataclasses():
    opts = InMemorySettings(**REQUIRED).options()
    assert opts == dataclasses.replace(SdkOptions(), flight_id=opts.flight_id)
    assert opts.http.timeout == 60.0
    assert opts.retry.max == 3
    assert opts.logging.level is LogLevel.WARN
    assert opts.flight_id


def test_flat_keywords_map_to_groups():
    opts = InMemorySettings(
        **REQUIRED,
        timeout=5.0,
        retry_max=7,
        cache_enabled=True,
        ws_ping_interval=1000,
        token_refresh_threshold=0.5,
        log_level="debug",
        log_http_body=True,
        flight_id="fixed",
        flags={"beta": True},
    ).options()
    assert opts.http.timeout == 5.0
    assert opts.http.connect_timeout == 10.0
    assert opts.retry.max == 7
    assert opts.cache.enabled is True
    assert opts.ws.ping_interval == 1000
    assert opts.token_refresh.threshold == 0.5
    assert opts.logging.level is LogLevel.DEBUG
    assert opts.logging.http_body is True
    assert opts.flight_id == "fixed"
    assert opts.flags == {"beta": True}


def _option_at(opts: SdkOptions, group: str | None, name: str):
    return getattr(opts if group is None else getattr(opts, group), name)


def _non_default(value):
    if isinstance(value, LogLevel):
        return "ERROR" if value is not LogLevel.ERROR else "DEBUG"
    if isinstance(value, bool):
        return not value
    if isinstance(value, (int, float)):
        return value + 1
    if isinstance(value, str):
        return value + "-changed"
    if isinstance(value, tuple):
        return ("changed",)
    return {"changed": True}


@pytest.mark.parametrize("key", sorted(_FLAT_OPTIONS))
def test_every_flat_keyword_reaches_options(key):
    group, name = _FLAT_OPTIONS[key]
    default = _option_at(SdkOptions(flight_id="fid"), group, name)
    value = 0.5 if key == "token_refresh_threshold" else _non_default(default)
    opts = InMemorySettings(**REQUIRED, **{key: value}).options()
    expected = LogLevel[value] if key == "log_level" else value
    assert _option_at(opts, group, name) == expected


def test_typed_options_used_as_is():
    given = SdkOptions(retry=RetryOptions(max=9))
    assert InMemorySettings(**REQUIRED, options=given).options() is given


def test_typed_and_flat_options_together_raise():
    with pytest.raises(AccelByteError, match="retry_max") as exc:
        InMemorySettings(**REQUIRED, options=SdkOptions(), retry_max=5)
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_invalid_log_level_raises():
    with pytest.raises(
        AccelByteError,
        match="ConfigError: log_level must be one of: Verbose, Debug, Info, Warning, Error, Off",
    ) as exc:
        InMemorySettings(**REQUIRED, log_level="LOUD")
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_options_are_immutable():
    opts = InMemorySettings(**REQUIRED, flags={"beta": True}).options()
    with pytest.raises(dataclasses.FrozenInstanceError):
        opts.retry.max = 99  # type: ignore[misc]
    with pytest.raises(TypeError):
        opts.flags["beta"] = False  # type: ignore[index]


def test_flags_copied_from_caller():
    flags = {"beta": True}
    opts = SdkOptions(flags=flags)
    flags["beta"] = False
    assert opts.flags["beta"] is True


def test_decorators_pass_options_through(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog"])
    base = InMemorySettings(**REQUIRED, retry_max=4)
    wrapped = CliArgConfigProvider(EnvVarConfigProvider(base))
    assert wrapped.options() is base.options()


def test_build_config_provider_exposes_options(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog"])
    cfg = build_config_provider(**REQUIRED, timeout=12.5)
    assert cfg.options().http.timeout == 12.5


def test_json_flat_keys_reach_options(tmp_path):
    (tmp_path / "accelbyte_sdk_config.json").write_text(
        json.dumps({"default": {**REQUIRED, "retry_max": 6, "log_level": "ERROR"}}),
        encoding="utf-8",
    )
    opts = build_from_json(base_path=str(tmp_path)).options()
    assert opts.retry.max == 6
    assert opts.logging.level is LogLevel.ERROR


def test_ab_flags_env_json_string(monkeypatch):
    monkeypatch.setenv("AB_FLAGS", '{"beta": true, "legacy": "false"}')
    opts = build_config_provider(**REQUIRED).options()
    assert dict(opts.flags) == {"beta": True, "legacy": False}


def test_ab_flags_env_key_value_string(monkeypatch):
    monkeypatch.setenv("AB_FLAGS", "beta=true, legacy=0,bare")
    opts = build_config_provider(**REQUIRED).options()
    assert dict(opts.flags) == {"beta": True, "legacy": False, "bare": True}


def test_ab_flags_invalid_is_config_error(monkeypatch):
    monkeypatch.setenv("AB_FLAGS", "beta=maybe")
    with pytest.raises(Exception) as e:
        build_config_provider(**REQUIRED).options()
    assert "ConfigError" in str(e.value)
