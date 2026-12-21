# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAdminConcurrentRecordRequest,
    ModelsBulkGetGameRecordRequest,
    ModelsBulkGetGameRecordResponse,
    ModelsConcurrentRecordRequest,
    ModelsGameRecordAdminResponse,
    ModelsGameRecordRequest,
    ModelsGameRecordResponse,
    ModelsListGameRecordKeysResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GameRecordsResource:
    """Public game-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def update_concurrent(
        self,
        *,
        key: str,
        body: ModelsConcurrentRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates or replaces a game record with optimistic concurrency control

        Creates a new game record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. Uses optimistic concurrency control: include `updatedAt` from the current record; the server returns 412 if the record has changed since the last fetch. `__META` is a reserved field; the server ignores it if included. For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/concurrent/records/{key}"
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

    async def bulk_get(
        self,
        *,
        body: ModelsBulkGetGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetGameRecordResponse]:
        """Retrieves game records in bulk

        Retrieves up to 20 game records by key in a single request.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/records/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetGameRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordResponse]:
        """Retrieves a game record

        Get game record by its key.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordResponse]:
        """Creates or replaces a game record

        Creates a new game record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. `__META` is a reserved field; the server ignores it if included. For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        body: ModelsGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordResponse]:
        """Creates or appends a game record

        Creates a new game record or appends to an existing one. Append behavior merges new JSON keys into the existing record without removing existing keys. `__META` is a reserved field; the server ignores it if included. For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a game record

        Deletes a game record by its key.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminGameRecordsResource:
    """Admin game-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def update_concurrent(
        self,
        *,
        key: str,
        body: ModelsAdminConcurrentRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates or replaces a game record with optimistic concurrency control

        Creates a new game record or replaces an existing one for the specified namespace. Uses optimistic concurrency control: include the `updatedAt` timestamp from the latest fetch; if the record has changed since then, the server returns 412 and the client must re-fetch and retry.

        The `set_by` field controls which party can update the record: `SERVER` allows only server-side writes; `CLIENT` allows both client and server writes. Defaults to `CLIENT`.

        `__META` is a reserved field name; do not use it in record values.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/concurrent/records/{key}"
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

    async def list(
        self,
        *,
        limit: int,
        offset: int,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListGameRecordKeysResponse]:
        """Lists game record keys

        Lists game record keys for the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            query: Query, search game records by key
            tags: Filter list by tags, max 5 tags per request
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if query is not None:
            builder = builder.with_query_param("query", query)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        builder = builder.with_query_param("limit", limit)
        builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListGameRecordKeysResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordAdminResponse]:
        """Retrieves a game record by key

        Get a record by its key in namespace-level.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordAdminResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordAdminResponse]:
        """Creates or replaces a game record

        Creates a new game record or replaces an existing one for the specified namespace. Replace behavior overwrites the entire record with the new JSON.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `set_by`: Controls which party can update the record. `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.
        - `tags`: Array of strings for categorising the record.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordAdminResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        body: ModelsGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameRecordAdminResponse]:
        """Creates or appends a game record

        Creates a new game record or appends to an existing one for the specified namespace. Append behavior merges JSON objects recursively: the merge preserves existing keys and adds new ones.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `set_by`: Controls which party can update the record. `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.
        - `ttl_config`: TTL configuration; set `action` to `DELETE` to remove the record when it expires.
        - `tags`: Array of strings for categorising the record.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameRecordAdminResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a game record

        Permanently deletes the specified game record from the namespace. This action cannot be undone.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records/{key}"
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
        """Deletes the TTL configuration for a game record

        Removes the TTL configuration for the specified game record. Once removed, the record will no longer expire automatically.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/records/{key}/ttl"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
