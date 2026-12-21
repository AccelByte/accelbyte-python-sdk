# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RestapiConfigResponse,
    RestapiReportingLimit,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminConfigResource:
    """Admin config endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        category: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiConfigResponse]:
        """Retrieves the reporting configuration for a namespace

        Retrieves the reporting rate-limit configuration for the namespace. Time intervals use nanoseconds. Without a configuration, the response returns service default values.

        Required permission: ADMIN:NAMESPACE:{namespace}:REPORTINGCONFIG [READ]

        Args:
            namespace: Game namespace
            category: Configuration category flag. 			set this to 'all' to retrieve all category configurations 			set this to 'extension' to retrieve [EXTENSION] category configurations 			leave it blank to retrieve core categories [UGC,USER,CHAT] configurations
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiConfigResponse.from_dict)

    async def upsert(
        self,
        *,
        body: RestapiReportingLimit | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiConfigResponse]:
        """Creates or updates the reporting configuration for a namespace

        Creates or updates the reporting rate-limit configuration for the namespace. Time intervals use nanoseconds.

        Required permission: ADMIN:NAMESPACE:{namespace}:REPORTINGCONFIG [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiConfigResponse.from_dict)
