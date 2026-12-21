# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Handwritten wrapper layer, above the generated services.

Nothing in core or in a service depends on this package::

    wrappers = Wrappers(sdk)
    result = await wrappers.iam.oauth2.login_with_password(username, password)
"""

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING, Any, TypeVar

from .iam import IamWrapper
from .ws import (
    ManagedChatService,
    ManagedDsHubService,
    ManagedLobbyService,
    ManagedWatchdogService,
)
from .iam.oauth2 import _DEFAULT_VALIDATOR

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK
    from accelbyte_sdk.core.interfaces import WebSocketConnection

_M = TypeVar("_M")


class Wrappers:
    """Entry point of the wrapper layer. Create one per ``AccelByteSDK`` and reuse it."""

    def __init__(self, sdk: AccelByteSDK, *, jwt_validator: Any = _DEFAULT_VALIDATOR) -> None:
        """``jwt_validator=None`` disables login-token validation (tests, trusted gateways)."""
        self._sdk = sdk
        self._jwt_validator = jwt_validator

    @cached_property
    def iam(self) -> IamWrapper:
        """The IAM wrappers (``iam.oauth2`` for logins), created on first access and cached on this object."""
        return IamWrapper(self._sdk, jwt_validator=self._jwt_validator)

    async def get_lobby(self, connection: WebSocketConnection | None = None) -> ManagedLobbyService:
        """The managed Lobby WebSocket service: explicit connect, reconnect-aware, one cached instance per SDK.

        A custom ``connection`` is only honoured on the first call.
        """
        return await self._managed(ManagedLobbyService, connection)

    async def get_chat(self, connection: WebSocketConnection | None = None) -> ManagedChatService:
        """The managed Chat WebSocket service: explicit connect, reconnect-aware, one cached instance per SDK.

        A custom ``connection`` is only honoured on the first call.
        """
        return await self._managed(ManagedChatService, connection)

    async def get_dshub(self, connection: WebSocketConnection | None = None) -> ManagedDsHubService:
        """The managed DSHub WebSocket service: explicit connect, reconnect-aware, one cached instance per SDK.

        A custom ``connection`` is only honoured on the first call.
        """
        return await self._managed(ManagedDsHubService, connection)

    async def get_watchdog(self, connection: WebSocketConnection | None = None) -> ManagedWatchdogService:
        """The managed AMS watchdog WebSocket service: explicit connect, reconnect-aware, one cached instance per SDK.

        A custom ``connection`` is only honoured on the first call.
        """
        return await self._managed(ManagedWatchdogService, connection)

    async def _managed(self, cls: type[_M], connection: WebSocketConnection | None) -> _M:
        registry = self._sdk.service_registry()
        try:
            return await registry.get(cls, self._sdk)
        except KeyError:
            registry.register(cls, lambda sdk: cls(sdk, connection))
            return await registry.get(cls, self._sdk)


__all__ = [
    "IamWrapper",
    "ManagedChatService",
    "ManagedDsHubService",
    "ManagedLobbyService",
    "ManagedWatchdogService",
    "Wrappers",
]
