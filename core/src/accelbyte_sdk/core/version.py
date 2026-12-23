# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

_USER_AGENT_PRODUCT = "accelbyte-python-sdk"
_DISTRIBUTIONS = ("accelbyte-py-sdk-core", "accelbyte-py-sdk")
# Reported when the distribution is not installed (running from a source tree, e.g. the sidecar).
DEFAULT_SDK_VERSION = "1.0.2"


def sdk_version() -> str:
    """Return the installed accelbyte-py-sdk-core package version, or DEFAULT_SDK_VERSION if not installed."""
    for dist in _DISTRIBUTIONS:
        try:
            return version(dist)
        except PackageNotFoundError:
            continue
    return DEFAULT_SDK_VERSION


def user_agent(app_name: str | None = None) -> str:
    """Return the default SDK User-Agent string: "accelbyte-python-sdk/<version>".

    ``app_name`` is accepted for compatibility and ignored.
    """
    return f"{_USER_AGENT_PRODUCT}/{sdk_version().strip()}"
