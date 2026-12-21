# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
from accelbyte_sdk.core.config import InMemorySettings
from accelbyte_sdk.core.types import AccelByteError, ErrorKind


def make_valid(**overrides):
    defaults = dict(
        base_url="https://demo.accelbyte.io",
        client_id="myclientid",
        client_secret="mysecret",
        namespace="mygame",
    )
    return InMemorySettings(**{**defaults, **overrides})


def test_required_fields_present():
    cfg = make_valid()
    assert cfg.base_url() == "https://demo.accelbyte.io"
    assert cfg.client_id() == "myclientid"
    assert cfg.namespace() == "mygame"


def test_missing_base_url_raises():
    with pytest.raises(AccelByteError, match="base_url") as exc:
        InMemorySettings(client_id="x", client_secret="y", namespace="z")
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_missing_client_id_raises():
    with pytest.raises(AccelByteError, match="client_id") as exc:
        InMemorySettings(base_url="https://x.com", client_secret="y", namespace="z")
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_unknown_field_is_ignored():
    cfg = make_valid(zzz=1, retry_maxx=5)
    assert cfg.base_url() == "https://demo.accelbyte.io"


def test_unknown_field_from_json_file_is_ignored(tmp_path):
    from accelbyte_sdk.core.config import build_from_json
    (tmp_path / "accelbyte_sdk_config.json").write_text(
        '{"default": {"base_url": "https://x", "client_id": "c", "client_secret": "s",'
        ' "namespace": "n", "future_key": 5}}',
        encoding="utf-8",
    )
    assert build_from_json(base_path=str(tmp_path)).namespace() == "n"


def test_publisher_namespace_fallback():
    cfg = make_valid()
    assert cfg.publisher_namespace() == "mygame"


def test_publisher_namespace_explicit():
    cfg = make_valid(publisher_namespace="mypub")
    assert cfg.publisher_namespace() == "mypub"


def test_defaults():
    cfg = make_valid()
    assert cfg.app_name() == "UnknownApp"
    assert cfg.app_version() == "0.0.0"
    assert cfg.redirect_uri() == ""
    assert cfg.get_environment() == "default"
    assert cfg.service_url("iam") is None


def test_service_url_override():
    cfg = make_valid(service_urls={"iam": "https://custom-iam.io"})
    assert cfg.service_url("iam") == "https://custom-iam.io"


def test_set_environment_notifies_listener():
    cfg = make_valid()
    received = []
    cfg.add_config_listener("test", lambda env: received.append(env))
    cfg.set_environment("production")
    assert received == ["production"]
    assert cfg.get_environment() == "production"


def test_remove_config_listener():
    cfg = make_valid()
    received = []
    cfg.add_config_listener("test", lambda env: received.append(env))
    cfg.remove_config_listener("test")
    cfg.set_environment("production")
    assert received == []
