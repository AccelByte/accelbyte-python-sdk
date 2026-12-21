# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Resolve a ``service_urls`` override from a URL path segment or a service name."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from accelbyte_sdk.core.interfaces import ConfigProvider

# Settings-Spec key for services whose URL path segment differs from it.
_SEGMENT_TO_KEY: dict[str, str] = {
    "game-telemetry": "gametelemetry",
    "agreement": "legal",
    "login-queue": "loginqueue",
}
# All spellings of one service, canonical key first.
_ALIASES: dict[str, tuple[str, ...]] = {
    key: (key, segment) for segment, key in _SEGMENT_TO_KEY.items()
}


def service_url_candidates(name: str) -> tuple[str, ...]:
    """Keys to try for ``name``: the name itself, then its canonical key and path-segment spellings."""
    key = _SEGMENT_TO_KEY.get(name, name)
    return tuple(dict.fromkeys((name, *_ALIASES.get(key, (key,)))))


def resolve_service_url(config: ConfigProvider, name: str) -> str | None:
    for candidate in service_url_candidates(name):
        url = config.service_url(candidate)
        if url:
            return url
    return None


def apply_service_url(config: ConfigProvider, url: str) -> str:
    """Settings-Spec resolution rule: an override replaces ``<base_url>/<service>`` in ``url``.

    One rule for REST requests and WebSocket URLs. Returns ``url`` unchanged when it is
    not under ``base_url`` or no override matches.
    """
    base = config.base_url().rstrip("/") + "/"
    if not url.startswith(base):
        return url
    tail = url[len(base):]
    # The service segment ends at the first "/" or "?"; the remainder keeps its query string.
    cut = min((i for i in (tail.find("/"), tail.find("?")) if i >= 0), default=len(tail))
    service, remainder = tail[:cut], tail[cut:]
    override = resolve_service_url(config, service)
    if not override:
        return url
    if remainder.startswith("/"):
        remainder = remainder[1:]
    return override.rstrip("/") + "/" + remainder
