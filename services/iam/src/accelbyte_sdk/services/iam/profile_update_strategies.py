# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelGetProfileUpdateStrategyConfigResponse,
    ModelSimpleProfileUpdateStrategyConfigs,
    ModelUpdateProfileUpdateStrategyConfigRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ProfileUpdateStrategiesResource:
    """Public profile-update-strategies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        field: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetProfileUpdateStrategyConfigResponse]:
        """Retrieves profile update strategies for a namespace

        Is for public user to get profile update strategy by namespace and field.
        Note: If the config is not found, this API will return a config with unlimited.

        Args:
            namespace: Game namespace
            field: Target field
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/profileUpdateStrategies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if field is not None:
            builder = builder.with_query_param("field", field)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetProfileUpdateStrategyConfigResponse.from_dict)


class AdminProfileUpdateStrategiesResource:
    """Admin profile-update-strategies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        field: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetProfileUpdateStrategyConfigResponse]:
        """Retrieves profile update strategies for a namespace

        Is for admin to get profile update strategy by namespace and field.
        Note: If the config is not found, this API will return a config with unlimited.

        Required permission: ADMIN:NAMESPACE:{namespace}:PROFILESTRATEGY [READ]

        Args:
            namespace: Game namespace
            field: Target field
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/profileUpdateStrategies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if field is not None:
            builder = builder.with_query_param("field", field)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetProfileUpdateStrategyConfigResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelUpdateProfileUpdateStrategyConfigRequest | dict[str, Any],
        field: str,
        namespace: str | None = None,
    ) -> Result[ModelSimpleProfileUpdateStrategyConfigs]:
        """Updates profile update strategies for a namespace

        Updates profile update strategies for the namespace with upsert behavior.

        Note: The 'config' field only applies when type is 'limited'.

        Required permission: ADMIN:NAMESPACE:{namespace}:PROFILESTRATEGY [UPDATE]

        Args:
            namespace: Game namespace
            field: Target field
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/profileUpdateStrategies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("field", field)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelSimpleProfileUpdateStrategyConfigs.from_dict)
