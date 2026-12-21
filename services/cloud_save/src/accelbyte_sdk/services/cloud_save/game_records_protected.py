# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAdminGameConcurrentRecordRequest,
    ModelsAdminGameRecordRequest,
    ModelsAdminGameRecordResponse,
    ModelsBulkGetAdminGameRecordRequest,
    ModelsBulkGetAdminGameRecordResponse,
    ModelsListAdminGameRecordKeysResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminGameRecordsProtectedResource:
    """Admin game-records-protected endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListAdminGameRecordKeysResponse]:
        """Lists admin game record keys

        Lists admin game record keys for the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            query: Query, search game records by key
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if query is not None:
            builder = builder.with_query_param("query", query)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListAdminGameRecordKeysResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelsBulkGetAdminGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetAdminGameRecordResponse]:
        """Retrieves admin game records by keys in bulk

        Retrieves admin game records by keys in bulk. Accepts up to 20 keys per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetAdminGameRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[ModelsAdminGameRecordResponse]:
        """Retrieves an admin game record by key

        Get a record by its key in namespace-level.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminGameRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsAdminGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAdminGameRecordResponse]:
        """Creates or replaces an admin game record

        Creates a new admin game record or replaces an existing one for the specified namespace. Replace behavior overwrites the entire record with the new JSON.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `tags`: Array of strings for categorising the record.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminGameRecordResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        body: ModelsAdminGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAdminGameRecordResponse]:
        """Creates or appends an admin game record

        Creates a new admin game record or appends to an existing one for the specified namespace. Append behavior merges JSON objects recursively: the merge preserves existing keys and adds new ones.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `tags`: Array of strings for categorising the record.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminGameRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an admin game record

        Permanently deletes the specified admin game record from the namespace. This action cannot be undone.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_ttl(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the TTL configuration for an admin game record

        Removes the TTL configuration for the specified admin game record. Once removed, the record will no longer expire automatically.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/adminrecords/{key}/ttl"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_concurrent(
        self,
        *,
        key: str,
        body: ModelsAdminGameConcurrentRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates or replaces an admin game record with optimistic concurrency control

        Creates a new admin game record or replaces an existing one for the specified namespace. Uses optimistic concurrency control: include the `updatedAt` timestamp from the latest fetch; if the record has changed since then, the server returns 412 and the client must re-fetch and retry.

        `__META` is a reserved field name; do not use it in record values.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/concurrent/adminrecords/{key}"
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
