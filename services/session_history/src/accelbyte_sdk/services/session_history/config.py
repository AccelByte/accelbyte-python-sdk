# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    EnvconfigConfiguration,
    LogconfigConfiguration,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_env(self) -> Result[EnvconfigConfiguration]:
        """Get Runtime Environment Variable Configuration

        Get Runtime Environment Configuration.&lt;br&gt;

        Required permission: ADMIN:CONFIG:ENV [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/sessionhistory/v1/admin/config/env")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EnvconfigConfiguration.from_dict)

    async def update_env(
        self,
        *,
        body: EnvconfigConfiguration | dict[str, Any],
    ) -> Result[EnvconfigConfiguration]:
        """Patch Update Runtime Environment Variable Configuration

        Update Runtime Environment Variable Configuration.&lt;br&gt;

        Required permission: ADMIN:CONFIG:ENV [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/sessionhistory/v1/admin/config/env")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, EnvconfigConfiguration.from_dict)

    async def get_log(self) -> Result[LogconfigConfiguration]:
        """Get Log Configuration

        Get Log Configuration.&lt;br&gt;

        Required permission: ADMIN:CONFIG:LOG [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/sessionhistory/v1/admin/config/log")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)

    async def update_log(
        self,
        *,
        body: LogconfigConfiguration | dict[str, Any],
    ) -> Result[LogconfigConfiguration]:
        """Patch Update Log Configuration

        Update Log Configuration.&lt;br&gt;

        Required permission: ADMIN:CONFIG:LOG [UPDATE]
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/sessionhistory/v1/admin/config/log")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, LogconfigConfiguration.from_dict)
