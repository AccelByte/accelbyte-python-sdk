# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Scheme rules for base_url and service_urls (Settings-Spec section 4 rule 6, Validation Rules).

Only secure schemes are allowed, for every host (loopback included). The AMS watchdog target
is the one plain-ws exception and never passes through here. Schemes are compared on the
parsed URL, never by matching string prefixes.
"""

from __future__ import annotations

from urllib.parse import urlsplit

from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import AccelByteError

_PLAIN_SCHEMES = frozenset({"http", "ws"})


def url_scheme(url: str) -> str:
    """Lower-case scheme token of ``url`` (empty when there is none)."""
    return urlsplit(url).scheme.lower()


def is_plain_scheme(url: str) -> bool:
    """True for the non-TLS scheme tokens (``http``, ``ws``)."""
    return url_scheme(url) in _PLAIN_SCHEMES


def insecure_scheme_error() -> AccelByteError:
    return AccelByteError(ErrorContext(ErrorKind.CONFIG_ERROR, "ConfigError: insecure scheme is not allowed"))


_SECURE_SCHEMES = frozenset({"https", "wss"})


def is_secure_scheme(url: str) -> bool:
    """True only for the ``https`` and ``wss`` scheme tokens."""
    return url_scheme(url) in _SECURE_SCHEMES


def check_service_url(url: str) -> None:
    """Raise the ``insecure scheme is not allowed`` ConfigError unless the URL is https or wss (any host)."""
    if not is_secure_scheme(url):
        raise insecure_scheme_error()
