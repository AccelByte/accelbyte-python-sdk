# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from collections.abc import Callable
from typing import Protocol
from accelbyte_sdk.core.interfaces import ConfigProvider
from accelbyte_sdk.core.types.sdk_options import SdkOptions


class _PreOptionsConfigProvider(ConfigProvider):
    """Implements only the methods that existed before options() was added."""

    def base_url(self) -> str:
        return "https://example.com"

    def client_id(self) -> str:
        return "id"

    def client_secret(self) -> str:
        return "secret"

    def namespace(self) -> str:
        return "ns"

    def publisher_namespace(self) -> str:
        return "pub"

    def redirect_uri(self) -> str | None:
        return None

    def sdk_version(self) -> str:
        return "0.0.0"

    def app_name(self) -> str:
        return "app"

    def app_version(self) -> str:
        return "1.0.0"

    def game_client_version(self) -> str | None:
        return None

    def service_url(self, name: str) -> str | None:
        return None

    def set_environment(self, env: str) -> None:
        pass

    def get_environment(self) -> str:
        return "dev"

    def add_config_listener(self, listener_id: str, fn: Callable[[str], None]) -> None:
        pass

    def remove_config_listener(self, listener_id: str) -> None:
        pass


def test_interfaces_are_protocols():
    assert Protocol in ConfigProvider.__mro__


def test_provider_written_before_options_still_instantiates():
    provider = _PreOptionsConfigProvider()
    assert isinstance(provider.options(), SdkOptions)


def test_default_options_are_stable_across_calls():
    provider = _PreOptionsConfigProvider()
    assert provider.options() is provider.options()
    assert provider.options().flight_id == provider.options().flight_id
