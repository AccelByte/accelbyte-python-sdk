# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Secure-scheme rules (Settings-Spec section 4 rule 6). Plain schemes are built from parts."""

import pytest

from accelbyte_sdk.core.config.url_security import check_service_url, url_scheme
from accelbyte_sdk.core.types import AccelByteError, ErrorKind
from accelbyte_sdk.core.ws.ws_service_base import _to_ws_scheme

PLAIN_HTTP = "http"
PLAIN_WS = "ws"


def _plain(scheme: str, host: str) -> str:
    return scheme + "://" + host


@pytest.mark.parametrize("scheme", [PLAIN_HTTP, PLAIN_WS])
@pytest.mark.parametrize("host", ["localhost:8080/", "127.0.0.1:1234/", "[::1]:1234", "LOCALHOST"])
def test_plain_scheme_rejected_for_loopback_too(scheme, host):
    with pytest.raises(AccelByteError) as exc:
        check_service_url(_plain(scheme, host))
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


@pytest.mark.parametrize("scheme", [PLAIN_HTTP, PLAIN_WS])
def test_plain_scheme_rejected_for_any_host(scheme):
    with pytest.raises(AccelByteError) as exc:
        check_service_url(_plain(scheme, "iam.internal/"))
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"
    assert exc.value.context.kind() == ErrorKind.CONFIG_ERROR


def test_secure_schemes_always_accepted():
    check_service_url("https://iam.internal/")
    check_service_url("wss://lobby.internal/x/")


def test_scheme_is_compared_case_insensitively():
    assert url_scheme("HTTPS://x.test") == "https"


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://x.test/", "wss://x.test/"),
        ("wss://x.test/", "wss://x.test/"),
    ],
)
def test_ws_derivation_maps_secure_schemes(url, expected):
    assert _to_ws_scheme(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        _plain(PLAIN_HTTP, "localhost:8080/a"),
        _plain(PLAIN_WS, "127.0.0.1:5555/b"),
        _plain(PLAIN_HTTP, "x.test/"),
    ],
)
def test_ws_derivation_rejects_every_plain_scheme_loopback_included(url):
    with pytest.raises(AccelByteError) as exc:
        _to_ws_scheme(url)
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"


@pytest.mark.parametrize("scheme", ["ftp", "file", "gopher"])
def test_other_schemes_rejected(scheme):
    with pytest.raises(AccelByteError) as exc:
        check_service_url(scheme + "://example.com/x")
    assert exc.value.context.message() == "ConfigError: insecure scheme is not allowed"
    with pytest.raises(ValueError):
        _to_ws_scheme(scheme + "://example.com/x")


def test_https_and_wss_allowed():
    check_service_url("https://example.com")
    check_service_url("wss://example.com")
