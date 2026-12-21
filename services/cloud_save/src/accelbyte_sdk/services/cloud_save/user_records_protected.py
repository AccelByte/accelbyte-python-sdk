# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAdminPlayerConcurrentRecordRequest,
    ModelsAdminPlayerRecordRequest,
    ModelsAdminPlayerRecordResponse,
    ModelsBulkGetAdminPlayerRecordRequest,
    ModelsBulkGetAdminPlayerRecordResponse,
    ModelsBulkUserIDsRequest,
    ModelsListAdminPlayerRecordKeysResponse,
    ModelsPlayerRecordConcurrentUpdateResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminUserRecordsProtectedResource:
    """Admin user-records-protected endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_by_key(
        self,
        *,
        key: str,
        body: ModelsBulkUserIDsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetAdminPlayerRecordResponse]:
        """Retrieves admin player records by user IDs in bulk

        Bulk get admin player record by userIds, max allowed 20 at a time.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/adminrecords/{key}/bulk"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetAdminPlayerRecordResponse.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListAdminPlayerRecordKeysResponse]:
        """Lists admin player record keys

        Lists admin player record keys for a user in the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            query: Query, search admin player records by key
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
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
        return parse(response.ok, ModelsListAdminPlayerRecordKeysResponse.from_dict)

    async def bulk_get(
        self,
        *,
        user_id: str,
        body: ModelsBulkGetAdminPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetAdminPlayerRecordResponse]:
        """Retrieves admin player records by key in bulk

        Retrieves admin player records by key for a user in bulk. Accepts up to 20 keys per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetAdminPlayerRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsAdminPlayerRecordResponse]:
        """Retrieves an admin player record by key

        Get a admin record in user-level (arbitrary JSON data) by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminPlayerRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsAdminPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAdminPlayerRecordResponse]:
        """Creates or replaces an admin player record

        Creates a new admin player record or replaces an existing one for the specified user. Replace behavior overwrites the entire record with the new JSON.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `tags`: Array of strings for categorising the record.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminPlayerRecordResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsAdminPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsAdminPlayerRecordResponse]:
        """Creates or appends an admin player record

        Creates a new admin player record or appends to an existing one for the specified user. Append behavior merges JSON objects recursively: the merge preserves existing keys and adds new ones.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `tags`: Array of strings for categorising the record.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAdminPlayerRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an admin player record

        Delete a record (arbitrary JSON data) in user-level with given key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_concurrent(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsAdminPlayerConcurrentRecordRequest | dict[str, Any],
        response_body: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordConcurrentUpdateResponse]:
        """Creates or replaces an admin player record with optimistic concurrency control

        Creates a new admin player record or replaces an existing one for the specified user. Uses optimistic concurrency control: include the `updatedAt` timestamp from the latest fetch; if the record has changed since then, the server returns 412 and the client must re-fetch and retry.

        `__META` is a reserved field name; do not use it in record values.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the admin player record.
            namespace: Game namespace
            user_id: AccelByte user ID
            response_body: Flag to tell the service to return non empty response
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/concurrent/adminrecords/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if response_body is not None:
            builder = builder.with_query_param("responseBody", response_body)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordConcurrentUpdateResponse.from_dict)
