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
    ModelsBulkGetAdminPlayerRecordResponse,
    ModelsBulkGetPlayerRecordResponse,
    ModelsBulkGetPlayerRecordSizeResponse,
    ModelsBulkGetPlayerRecordsRequest,
    ModelsBulkUpdatePlayerRecordByKeyResponse,
    ModelsBulkUpdatePlayerRecordResponse,
    ModelsBulkUpdatePlayerRecordsByKeyRequest,
    ModelsBulkUpdatePlayerRecordsRequest,
    ModelsBulkUserIDsRequest,
    ModelsBulkUserKeyRequest,
    ModelsConcurrentRecordRequest,
    ModelsListPlayerRecordKeysResponse,
    ModelsPlayerRecordConcurrentUpdateResponse,
    ModelsPlayerRecordRequest,
    ModelsPlayerRecordResponse,
    ModelsPlayerRecordSizeResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserRecordsResource:
    """Public user-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_public_by_key(
        self,
        *,
        key: str,
        body: ModelsBulkUserIDsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerRecordResponse]:
        """Retrieves public records for players in bulk

        Retrieves a public player record for up to 20 players by user ID. The response includes only records with `is_public=true`.

        Required permission: NAMESPACE:{namespace}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/bulk/records/{key}/public"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerRecordResponse.from_dict)

    async def list_my(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerRecordKeysResponse]:
        """Lists the current user's record keys

        Lists record keys belonging to the current user in the namespace. Supports pagination using `offset` and `limit`.

        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/me/records"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListPlayerRecordKeysResponse.from_dict)

    async def bulk_get_my(
        self,
        *,
        body: ModelsBulkGetPlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerRecordResponse]:
        """Retrieves records for the current user in bulk

        Retrieves up to 20 records for the current user by key in a single request.

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/me/records/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerRecordResponse.from_dict)

    async def delete_public(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player public record

        Deletes a player public record. Deprecated. Use the POST or PUT player record operations with `__META` instead.

        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/me/records/{key}/public"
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
        user_id: str,
        body: ModelsConcurrentRecordRequest | dict[str, Any],
        response_body: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordConcurrentUpdateResponse]:
        """Creates or replaces a player record with optimistic concurrency control

        Creates a new player record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. Uses optimistic concurrency control: include `updatedAt` from the current record; the server returns 412 if the record has changed since the last fetch. `__META` is a reserved field; the server ignores it if included. For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
            response_body: Flag to tell the service to return non empty response
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/concurrent/records/{key}"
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

    async def update_concurrent_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsConcurrentRecordRequest | dict[str, Any],
        response_body: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordConcurrentUpdateResponse]:
        """Creates or replaces a public player record with optimistic concurrency control

        Creates a new public player record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. Uses optimistic concurrency control: include `updatedAt` from the current record; the server returns 412 if the record has changed since the last fetch. `__META` is a reserved field; the server ignores it if included. For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
            response_body: Flag to tell the service to return non empty response
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/concurrent/records/{key}/public"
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

    async def list_public(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerRecordKeysResponse]:
        """Lists public record keys for a player

        Lists public record keys for the specified player. Supports offset-based pagination using the `limit` and `offset` parameters. Use the `tags` parameter to filter results (up to 5 tags per request).

        Required permission: NAMESPACE:{namespace}:USER:*:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/public"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListPlayerRecordKeysResponse.from_dict)

    async def bulk_get_public(
        self,
        *,
        user_id: str,
        body: ModelsBulkGetPlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerRecordResponse]:
        """Retrieves public records for a player in bulk

        Retrieves public record keys and payloads for the specified player in bulk. Each call supports up to 20 keys.

        Required permission: NAMESPACE:{namespace}:USER:*:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/public/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Retrieves a player record

        Returns a player record by its key.

        **Private Record**: Only the user who owns the record can retrieve it.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or replaces a player record

        Creates a new player record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. Only the record owner can update an existing record. The `__META` field controls visibility: set `is_public` to `true` to make the record publicly readable (default: `false`). For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or appends to a player record

        Creates a new player record or appends fields to an existing one. Append merges new JSON into the existing record recursively — the merge preserves existing fields. Only the record owner can update an existing record. The `__META` field controls visibility: set `is_public` to `true` to make the record publicly readable (default: `false`). For optimal performance, keep the record under 250 KB.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player record

        Delete player record by its key.
        Only user that own the player record could delete it.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}"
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

    async def get_public(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Retrieves a player's public record

        Retrieves a publicly visible record for the specified player. Only records with `is_public` set to `true` are accessible through this operation.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}/public"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def update_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or replaces a public player record

        Creates a new public player record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. `__META` is a reserved field; the server ignores it if included. **Deprecated**: use PUT `/records/{key}` with `__META.is_public: true` instead.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}/public"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def create_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or appends to a public player record

        Creates a new public player record or appends fields to an existing one. Append merges new JSON into the existing record recursively — the merge preserves existing fields. `__META` is a reserved field; the server ignores it if included. **Deprecated**: use POST or PUT to `/records/{key}` with `__META.is_public: true` instead.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/records/{key}/public"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)


class AdminUserRecordsResource:
    """Admin user-records endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_size(
        self,
        *,
        body: ModelsBulkUserKeyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerRecordSizeResponse]:
        """Retrieves player record sizes in bulk

        Retrieves record sizes for players by user ID and key in bulk, up to 20 entries per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/bulk/records/size"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerRecordSizeResponse.from_dict)

    async def bulk_update_by_key(
        self,
        *,
        key: str,
        body: ModelsBulkUpdatePlayerRecordsByKeyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsBulkUpdatePlayerRecordByKeyResponse]]:
        """Creates or replaces player records in bulk

        Creates new player records or replaces existing ones in bulk for the specified namespace. Accepts up to 10 user IDs per request, with a total request size limit of 5 MB. For optimal performance, keep the request under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/records/{key}/bulk"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                ModelsBulkUpdatePlayerRecordByKeyResponse.from_dict(x) for x in d
            ],
        )

    async def bulk_get_by_key(
        self,
        *,
        key: str,
        body: ModelsBulkUserIDsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerRecordResponse]:
        """Retrieves player records by user IDs in bulk

        Retrieves player record keys and values in bulk for the specified namespace. Accepts up to 20 user IDs per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/records/{key}/bulk"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerRecordResponse.from_dict)

    async def update_concurrent(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsAdminConcurrentRecordRequest | dict[str, Any],
        response_body: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordConcurrentUpdateResponse]:
        """Creates or replaces a player private record with optimistic concurrency control

        Creates a new player private record or replaces an existing one for the specified user. Uses optimistic concurrency control: include the `updatedAt` timestamp from the latest fetch; if the record has changed since then, the server returns 412 and the client must re-fetch and retry.

        The `set_by` field controls which party can update the record: `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.

        `__META` is a reserved field name; do not use it in record values.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
            response_body: Flag to tell the service to return non empty response
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/concurrent/records/{key}"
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

    async def update_concurrent_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsAdminConcurrentRecordRequest | dict[str, Any],
        response_body: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordConcurrentUpdateResponse]:
        """Creates or replaces a player public record with optimistic concurrency control

        Creates a new player public record or replaces an existing one for the specified user. Uses optimistic concurrency control: include the `updatedAt` timestamp from the latest fetch; if the record has changed since then, the server returns 412 and the client must re-fetch and retry.

        The `set_by` field controls which party can update the record: `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.

        `__META` is a reserved field name; do not use it in record values.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
            response_body: Flag to tell the service to return non empty response
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/concurrent/records/{key}/public"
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

    async def list_by_user_id(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerRecordKeysResponse]:
        """Lists player record keys

        Lists player record keys for a user in the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            query: Query, search player records by key
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records"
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
        return parse(response.ok, ModelsListPlayerRecordKeysResponse.from_dict)

    async def bulk_update(
        self,
        *,
        user_id: str,
        body: ModelsBulkUpdatePlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsBulkUpdatePlayerRecordResponse]]:
        """Creates or replaces player records in bulk

        Creates new player records or replaces existing ones in bulk for the specified user. Accepts up to 10 records per request, with a total request size limit of 5 MB. For optimal performance, keep the request under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsBulkUpdatePlayerRecordResponse.from_dict(x) for x in d],
        )

    async def bulk_get(
        self,
        *,
        user_id: str,
        body: ModelsBulkGetPlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetAdminPlayerRecordResponse]:
        """Retrieves player records by record keys in bulk

        Retrieves player record keys and values in bulk for the specified user. Accepts up to 20 keys per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/bulk"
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
    ) -> Result[ModelsPlayerRecordResponse]:
        """Retrieves a player record by key

        Get a record in user-level (arbitrary JSON data) by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or replaces a player record

        Creates a new player record or replaces an existing one for the specified user. Replace behavior overwrites the entire record with the new JSON.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `set_by`: Controls which party can update the record. `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.
        - `is_public`: Whether the record is publicly readable. Defaults to `false`.
        - `tags`: Array of strings for categorising the record.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def create(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or appends a player record

        Creates a new player record or appends to an existing one for the specified user. Append behavior merges JSON objects recursively: the merge preserves existing keys and adds new ones.

        Include record metadata using the `__META` field in the record object. Supported metadata:
        - `set_by`: Controls which party can update the record. `SERVER` allows only server-side writes; `CLIENT` allows both. Defaults to `CLIENT`.
        - `is_public`: Whether the record is publicly readable. Defaults to `false`.
        - `tags`: Array of strings for categorising the record.

        For optimal performance, keep the record under 250 KB.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player record

        Delete a record (arbitrary JSON data) in user-level with given key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}"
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

    async def get_public(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Retrieves a player public record

        Get a record in user-level (arbitrary JSON data) by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}/public"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def update_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or replaces a player public record

        Creates a new player public record or replaces an existing one. Replace behavior overwrites the entire record with the new JSON. Deprecated. Use the POST or PUT player record operations with `__META` instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}/public"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def create_public(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordResponse]:
        """Creates or appends a player public record

        Creates a new player public record or appends to an existing one. Append behavior merges new JSON keys into the existing record without removing existing keys. Deprecated. Use the POST or PUT player record operations with `__META` instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}/public"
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
        return parse(response.ok, ModelsPlayerRecordResponse.from_dict)

    async def delete_public(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player public record

        Deletes a player public record. Deprecated. Use the POST or PUT player record operations with `__META` instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}/public"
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

    async def get_size(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerRecordSizeResponse]:
        """Retrieves the size of a player record

        Returns the storage size in bytes of the specified player record. Useful for quota management and storage monitoring.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/records/{key}/size"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerRecordSizeResponse.from_dict)
