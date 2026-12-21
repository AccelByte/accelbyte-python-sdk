# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""``log_redact_keys`` setting: JSON array, env var, CLI argument, typed option."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from accelbyte_sdk.core.config import InMemorySettings, build_config_provider, build_from_json
from accelbyte_sdk.core.config.in_memory_settings import known_setting_keys
from accelbyte_sdk.core.types import AccelByteError, ErrorKind, SdkOptions

REQ = dict(base_url="https://base.io", client_id="cid", client_secret="csec", namespace="ns")
CONFIG = "accelbyte_sdk_config.json"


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


def test_known_key_and_default_empty():
    assert "log_redact_keys" in known_setting_keys()
    assert InMemorySettings(**REQ).options().logging.redact_keys == ()
    assert SdkOptions().logging.redact_keys == ()


def test_keyword_list_is_stripped_and_tupled():
    opts = InMemorySettings(**REQ, log_redact_keys=["alpha", " beta ", ""]).options()
    assert opts.logging.redact_keys == ("alpha", "beta")


def test_keyword_comma_string_is_split():
    opts = InMemorySettings(**REQ, log_redact_keys="alpha, beta,,gamma").options()
    assert opts.logging.redact_keys == ("alpha", "beta", "gamma")


@pytest.mark.parametrize("bad", [5, [1, 2], {"a": 1}])
def test_invalid_value_is_config_error(bad):
    with pytest.raises(AccelByteError) as exc:
        InMemorySettings(**REQ, log_redact_keys=bad)
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_json_file_array(isolated):
    (isolated / CONFIG).write_text(
        json.dumps({**REQ, "http_enable_body_logging": True, "log_redact_keys": ["fileKey"]}),
        encoding="utf-8",
    )
    opts = build_from_json().options()
    assert opts.logging.redact_keys == ("fileKey",)
    assert opts.logging.http_body is True


def test_env_var_comma_separated(isolated, monkeypatch):
    monkeypatch.setenv("AB_LOG_REDACT_KEYS", "envA,envB")
    cfg = build_config_provider(**REQ)
    assert cfg.options().logging.redact_keys == ("envA", "envB")


def test_cli_argument(isolated, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "-ABlogRedactKeys=cliA,cliB"])
    cfg = build_config_provider(**REQ)
    assert cfg.options().logging.redact_keys == ("cliA", "cliB")


def test_typed_options_win_over_file_list(isolated):
    (isolated / CONFIG).write_text(json.dumps({**REQ, "log_redact_keys": ["fileKey"]}), encoding="utf-8")
    given = SdkOptions()
    cfg = build_from_json(options=given)
    assert cfg.options() is given
