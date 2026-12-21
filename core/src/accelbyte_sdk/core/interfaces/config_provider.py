# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from abc import abstractmethod
from typing import Protocol
from collections.abc import Callable
from accelbyte_sdk.core.types.sdk_options import SdkOptions

# Shared so the default flight_id stays stable for the process.
_DEFAULT_OPTIONS = SdkOptions()


class ConfigProvider(Protocol):
    @abstractmethod
    def base_url(self) -> str: ...

    @abstractmethod
    def client_id(self) -> str: ...

    @abstractmethod
    def client_secret(self) -> str: ...

    @abstractmethod
    def namespace(self) -> str: ...

    @abstractmethod
    def publisher_namespace(self) -> str: ...

    @abstractmethod
    def redirect_uri(self) -> str | None: ...

    @abstractmethod
    def sdk_version(self) -> str: ...

    @abstractmethod
    def app_name(self) -> str: ...

    @abstractmethod
    def app_version(self) -> str: ...

    @abstractmethod
    def service_url(self, name: str) -> str | None: ...

    @abstractmethod
    def set_environment(self, env: str) -> None: ...

    @abstractmethod
    def get_environment(self) -> str: ...

    @abstractmethod
    def add_config_listener(self, listener_id: str, fn: Callable[[str], None]) -> None: ...

    @abstractmethod
    def remove_config_listener(self, listener_id: str) -> None: ...

    # Added after the initial interface; the default keeps existing
    # implementations working. New members should follow this pattern.
    def options(self) -> SdkOptions:
        return _DEFAULT_OPTIONS

    def game_client_version(self) -> str | None: ...
