# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import os
from collections.abc import Callable
from accelbyte_sdk.core.interfaces import ConfigProvider
from accelbyte_sdk.core.types.sdk_options import SdkOptions

_FIELD_TO_ENV: dict[str, str] = {
    "base_url": "AB_BASE_URL",
    "client_id": "AB_CLIENT_ID",
    "client_secret": "AB_CLIENT_SECRET",
    "namespace": "AB_NAMESPACE",
    "publisher_namespace": "AB_PUBLISHER_NAMESPACE",
    "redirect_uri": "AB_REDIRECT_URI",
    "app_name": "AB_APP_NAME",
    "app_version": "AB_APP_VERSION",
    "game_client_version": "AB_GAME_CLIENT_VERSION",
    "environment": "AB_ENVIRONMENT",
}


class EnvVarConfigProvider(ConfigProvider):
    def __init__(self, inner: ConfigProvider) -> None:
        self._inner = inner
        self._explicit_env: str | None = None

    def _env(self, field: str) -> str | None:
        return os.environ.get(_FIELD_TO_ENV.get(field, ""))

    def base_url(self) -> str:
        return self._env("base_url") or self._inner.base_url()

    def client_id(self) -> str:
        return self._env("client_id") or self._inner.client_id()

    def client_secret(self) -> str:
        return self._env("client_secret") or self._inner.client_secret()

    def namespace(self) -> str:
        return self._env("namespace") or self._inner.namespace()

    def publisher_namespace(self) -> str:
        return self._env("publisher_namespace") or self._inner.publisher_namespace()

    def redirect_uri(self) -> str | None:
        return self._env("redirect_uri") or self._inner.redirect_uri()

    def sdk_version(self) -> str:
        return self._inner.sdk_version()

    def app_name(self) -> str:
        return self._env("app_name") or self._inner.app_name()

    def app_version(self) -> str:
        return self._env("app_version") or self._inner.app_version()

    def game_client_version(self) -> str | None:
        return self._env("game_client_version") or self._inner.game_client_version()

    def service_url(self, name: str) -> str | None:
        return self._inner.service_url(name)

    def set_environment(self, env: str) -> None:
        self._explicit_env = env
        self._inner.set_environment(env)

    def get_environment(self) -> str:
        return self._explicit_env or self._env("environment") or self._inner.get_environment()

    def add_config_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        self._inner.add_config_listener(listener_id, fn)

    def remove_config_listener(self, listener_id: str) -> None:
        self._inner.remove_config_listener(listener_id)

    def options(self) -> SdkOptions:
        return self._inner.options()
