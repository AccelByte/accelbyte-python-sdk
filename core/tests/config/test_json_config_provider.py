# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json
import pytest
from pathlib import Path
from accelbyte_sdk.core.config import build_from_json
from accelbyte_sdk.core.types import AccelByteError, ErrorKind

CONFIG_FILE = "accelbyte_sdk_config.json"
OAUTH_FILE = "accelbyte_sdk_oauth.json"


def write(path: Path, data) -> None:
    path.write_text(json.dumps(data), encoding="utf-8")


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    # Keep the real cwd and ~/.accelbyte out of the search path.
    cwd = tmp_path / "cwd"
    home = tmp_path / "home"
    cwd.mkdir()
    home.mkdir()
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(Path, "home", staticmethod(lambda: home))
    return cwd, home


def required(**overrides):
    return {
        "base_url": "https://base.io",
        "client_id": "cid",
        "client_secret": "csec",
        "namespace": "ns",
        **overrides,
    }


def test_default_slot_loaded(isolated):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {"default": required()})
    cfg = build_from_json()
    assert cfg.base_url() == "https://base.io"
    assert cfg.namespace() == "ns"


def test_environment_slot_overlays_default(isolated):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {
        "default": required(),
        "prod": {"base_url": "https://prod.io"},
    })
    cfg = build_from_json(environment="prod")
    assert cfg.base_url() == "https://prod.io"
    assert cfg.namespace() == "ns"
    assert cfg.get_environment() == "prod"


def test_unknown_environment_falls_back_to_default(isolated):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {"default": required()})
    cfg = build_from_json(environment="staging")
    assert cfg.base_url() == "https://base.io"


def test_oauth_file_overrides_config_file(isolated):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {"default": required(client_secret="from-config")})
    write(cwd / OAUTH_FILE, {"default": {"client_secret": "from-oauth"}})
    cfg = build_from_json()
    assert cfg.client_secret() == "from-oauth"


def test_kwargs_override_both_files(isolated):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {"default": required()})
    write(cwd / OAUTH_FILE, {"default": {"client_id": "from-oauth"}})
    cfg = build_from_json(client_id="from-kwargs", base_url="https://kwargs.io")
    assert cfg.client_id() == "from-kwargs"
    assert cfg.base_url() == "https://kwargs.io"


def test_missing_files_behave_as_empty(isolated):
    cfg = build_from_json(**required())
    assert cfg.base_url() == "https://base.io"


def test_home_dir_used_when_cwd_has_no_file(isolated):
    _, home = isolated
    (home / ".accelbyte").mkdir()
    write(home / ".accelbyte" / CONFIG_FILE, {"default": required(namespace="homens")})
    cfg = build_from_json()
    assert cfg.namespace() == "homens"


def test_cwd_takes_precedence_over_home(isolated):
    cwd, home = isolated
    (home / ".accelbyte").mkdir()
    write(home / ".accelbyte" / CONFIG_FILE, {"default": required(namespace="homens")})
    write(cwd / CONFIG_FILE, {"default": required(namespace="cwdns")})
    cfg = build_from_json()
    assert cfg.namespace() == "cwdns"


def test_explicit_base_path_skips_search_dirs(isolated, tmp_path):
    cwd, _ = isolated
    write(cwd / CONFIG_FILE, {"default": required(namespace="cwdns")})
    explicit = tmp_path / "explicit"
    explicit.mkdir()
    write(explicit / CONFIG_FILE, {"default": required(namespace="explicitns")})
    cfg = build_from_json(base_path=str(explicit))
    assert cfg.namespace() == "explicitns"


def test_malformed_json_raises_config_error(isolated):
    cwd, _ = isolated
    (cwd / CONFIG_FILE).write_text('{"default": {"base_url": "x",}}', encoding="utf-8")
    with pytest.raises(AccelByteError, match=CONFIG_FILE) as exc:
        build_from_json()
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR
    assert exc.value.context.cause() is not None


def test_non_object_json_raises_config_error(isolated):
    cwd, _ = isolated
    write(cwd / OAUTH_FILE, ["not", "an", "object"])
    with pytest.raises(AccelByteError, match="JSON object") as exc:
        build_from_json(**required())
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR
