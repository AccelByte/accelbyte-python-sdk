# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk.core.version import sdk_version, user_agent


def test_user_agent_no_app_name():
    ua = user_agent()
    assert ua == f"accelbyte-python-sdk/{sdk_version()}"
    assert "(" not in ua


def test_user_agent_ignores_app_name():
    assert user_agent("MyGame") == f"accelbyte-python-sdk/{sdk_version()}"


def test_user_agent_whitespace_app_name():
    assert "(" not in user_agent("   ")
    assert user_agent("   ") == user_agent()


def test_sdk_version_reads_core_distribution(monkeypatch):
    from accelbyte_sdk.core import version as v

    seen = []

    def fake(dist):
        seen.append(dist)
        if dist == "accelbyte-py-sdk-core":
            return "9.9.9"
        raise v.PackageNotFoundError(dist)

    monkeypatch.setattr(v, "version", fake)
    assert v.sdk_version() == "9.9.9"
    assert seen[0] == "accelbyte-py-sdk-core"
