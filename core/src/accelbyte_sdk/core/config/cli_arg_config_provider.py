# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import re
import sys
from collections.abc import Callable
from accelbyte_sdk.core.interfaces import ConfigProvider
from accelbyte_sdk.core.config.in_memory_settings import known_setting_keys
from accelbyte_sdk.core.types.sdk_options import SdkOptions

def _camel_to_snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _parse_argv() -> dict[str, str]:
    """``-AB<camelCase>=value`` -> {snake_case: value} for every known settings key."""
    known = known_setting_keys()
    result: dict[str, str] = {}
    for arg in sys.argv[1:]:
        if arg.startswith("-AB") and "=" in arg:
            key, _, val = arg[3:].partition("=")
            field = _camel_to_snake(key)
            if field in known and field != "service_urls":
                result[field] = val
    return result


class CliArgConfigProvider(ConfigProvider):
    def __init__(self, inner: ConfigProvider) -> None:
        self._inner = inner
        self._overrides = _parse_argv()
        self._explicit_env: str | None = None

    def _get(self, field: str, fallback: str) -> str:
        return self._overrides.get(field, fallback)

    def base_url(self) -> str:
        return self._get("base_url", self._inner.base_url())

    def client_id(self) -> str:
        return self._get("client_id", self._inner.client_id())

    def client_secret(self) -> str:
        return self._get("client_secret", self._inner.client_secret())

    def namespace(self) -> str:
        return self._get("namespace", self._inner.namespace())

    def publisher_namespace(self) -> str:
        return self._get("publisher_namespace", self._inner.publisher_namespace())

    def redirect_uri(self) -> str | None:
        return self._overrides.get("redirect_uri") or self._inner.redirect_uri()

    def sdk_version(self) -> str:
        return self._inner.sdk_version()

    def app_name(self) -> str:
        return self._get("app_name", self._inner.app_name())

    def app_version(self) -> str:
        return self._get("app_version", self._inner.app_version())

    def game_client_version(self) -> str | None:
        return self._overrides.get("game_client_version") or self._inner.game_client_version()

    def service_url(self, name: str) -> str | None:
        return self._inner.service_url(name)

    def set_environment(self, env: str) -> None:
        self._explicit_env = env
        self._inner.set_environment(env)

    def get_environment(self) -> str:
        return self._explicit_env or self._get("environment", self._inner.get_environment())

    def add_config_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        self._inner.add_config_listener(listener_id, fn)

    def remove_config_listener(self, listener_id: str) -> None:
        self._inner.remove_config_listener(listener_id)

    def options(self) -> SdkOptions:
        return self._inner.options()
