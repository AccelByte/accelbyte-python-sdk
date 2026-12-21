# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsPaginatedGetConfigsResponse,
    ModelsUpdateConfigRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetConfigsResponse]:
        """Retrieves configuration settings paginated

        Get config paginated

        Required permission: ADMIN:NAMESPACE:{namespace}:UGCCONFIG [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/configs"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGetConfigsResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsUpdateConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a configuration value

        Updates a configuration value, creating the key if it does not exist. Allowed keys: contentReview (values: enabled, disabled).

        Required permission: ADMIN:NAMESPACE:{namespace}:UGCCONFIG [UPDATE]

        Args:
            key: Configuration key to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/configs/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
