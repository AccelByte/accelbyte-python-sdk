# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsCreateTypeRequest,
    ModelsCreateTypeResponse,
    ModelsPaginatedGetTypeResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class TypesResource:
    """Public types endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetTypeResponse]:
        """Lists available content types in a namespace

        Get available types paginated

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/types"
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
        return parse(response.ok, ModelsPaginatedGetTypeResponse.from_dict)


class AdminTypesResource:
    """Admin types endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGetTypeResponse]:
        """Lists available content types in a namespace

        Get available types paginated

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
                + "/ugc/v1/admin/namespaces/{namespace}/types"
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
        return parse(response.ok, ModelsPaginatedGetTypeResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsCreateTypeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateTypeResponse]:
        """Creates a type and subtype in the namespace

        Creates a new type and subtype

        Required permission: ADMIN:NAMESPACE:{namespace}:UGCCONFIG [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/types"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateTypeResponse.from_dict)

    async def update(
        self,
        *,
        type_id: str,
        body: ModelsCreateTypeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateTypeResponse]:
        """Updates a type and its subtypes

        Updates a type and subtype

        Required permission: ADMIN:NAMESPACE:{namespace}:UGCCONFIG [UPDATE]

        Args:
            namespace: Game namespace
            type_id: Unique identifier of the type to update.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/types/{typeId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("typeId", type_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateTypeResponse.from_dict)

    async def delete(
        self,
        *,
        type_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a type by ID

        Delete existing type

        Required permission: ADMIN:NAMESPACE:{namespace}:UGCCONFIG [DELETE]

        Args:
            namespace: Game namespace
            type_id: Unique identifier of the type to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/types/{typeId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("typeId", type_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
