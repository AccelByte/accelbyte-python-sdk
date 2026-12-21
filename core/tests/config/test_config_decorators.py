# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import os
import sys
import json
import tempfile
from pathlib import Path
from accelbyte_sdk.core.config import CliArgConfigProvider, EnvVarConfigProvider, InMemorySettings, build_config_provider


def base_cfg():
    return InMemorySettings(
        base_url="https://base.io",
        client_id="baseid",
        client_secret="basesecret",
        namespace="basens",
    )


def test_env_var_overrides_base_url(monkeypatch):
    monkeypatch.setenv("AB_BASE_URL", "https://env.io")
    cfg = EnvVarConfigProvider(base_cfg())
    assert cfg.base_url() == "https://env.io"


def test_env_var_falls_through(monkeypatch):
    monkeypatch.delenv("AB_BASE_URL", raising=False)
    cfg = EnvVarConfigProvider(base_cfg())
    assert cfg.base_url() == "https://base.io"


def test_env_var_namespace(monkeypatch):
    monkeypatch.setenv("AB_NAMESPACE", "envns")
    cfg = EnvVarConfigProvider(base_cfg())
    assert cfg.namespace() == "envns"


def test_cli_arg_overrides(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "-ABbaseUrl=https://cli.io"])
    cfg = CliArgConfigProvider(base_cfg())
    assert cfg.base_url() == "https://cli.io"


def test_cli_arg_falls_through(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog"])
    cfg = CliArgConfigProvider(base_cfg())
    assert cfg.base_url() == "https://base.io"


def test_build_config_provider_returns_config():
    cfg = build_config_provider(
        base_url="https://demo.io",
        client_id="cid",
        client_secret="csec",
        namespace="ns",
    )
    assert cfg.base_url() == "https://demo.io"
    assert cfg.namespace() == "ns"
