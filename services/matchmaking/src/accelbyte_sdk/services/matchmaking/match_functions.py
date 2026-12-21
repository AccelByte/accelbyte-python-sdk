# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIListMatchFunctionsResponse,
    APIMatchFunctionConfig,
    APIMatchFunctionRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminMatchFunctionsResource:
    """Admin match-functions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[APIListMatchFunctionsResponse]:
        """Lists match functions in the namespace

        Lists match functions registered in the namespace. Pagination is offset-based using the limit and offset query parameters.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:FUNCTIONS [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-functions"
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
        return parse(response.ok, APIListMatchFunctionsResponse.from_dict)

    async def create(
        self,
        *,
        body: APIMatchFunctionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates a match function

        Creates a new matchmaking function.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:FUNCTIONS [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-functions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        name: str,
        namespace: str | None = None,
    ) -> Result[APIMatchFunctionConfig]:
        """Retrieves a match function by name

        Returns a custom match function by its name.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:FUNCTIONS [READ]

        Args:
            name: Name of the custom match function
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-functions/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchFunctionConfig.from_dict)

    async def update(
        self,
        *,
        name: str,
        body: APIMatchFunctionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIMatchFunctionConfig]:
        """Updates a match function

        Updates an existing matchmaking function.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:FUNCTIONS [UPDATE]

        Args:
            name: Name of the match function
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-functions/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIMatchFunctionConfig.from_dict)

    async def delete(
        self,
        *,
        name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a match function

        Deletes an existing match function.

        Required permission: NAMESPACE:{namespace}:MATCHMAKING:FUNCTIONS [DELETE]

        Args:
            name: Name of the match function
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/namespaces/{namespace}/match-functions/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
