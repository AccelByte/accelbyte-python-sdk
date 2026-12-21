# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class WatchdogsResource:
    """Public watchdogs endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def connect_local(
        self,
        *,
        watchdog_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Connects a local watchdog

        Supports local dedicated server development scenarios.

        Required permission: NAMESPACE:{namespace}:AMS:LOCALDS [CREATE]

        Args:
            namespace: Game namespace
            watchdog_id: Identifier for the local watchdog to connect.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/namespaces/{namespace}/local/{watchdogID}/connect"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("watchdogID", watchdog_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def connect(
        self,
        *,
        watchdog_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Connects a watchdog

        Connects the specified watchdog.

        Required permission: NAMESPACE:{namespace}:ARMADA:WATCHDOG [CREATE]

        Args:
            namespace: Game namespace
            watchdog_id: Identifier for the watchdog to connect.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/namespaces/{namespace}/watchdogs/{watchdogID}/connect"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("watchdogID", watchdog_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
