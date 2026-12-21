# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsBinaryRecordRequest,
    ModelsBulkGetPlayerBinaryRecordResponse,
    ModelsBulkGetPlayerRecordsRequest,
    ModelsBulkUserIDsRequest,
    ModelsListPlayerBinaryRecordsResponse,
    ModelsPlayerBinaryRecordCreate,
    ModelsPlayerBinaryRecordMetadataPublicRequest,
    ModelsPlayerBinaryRecordMetadataRequest,
    ModelsPlayerBinaryRecordResponse,
    ModelsPublicPlayerBinaryRecordCreate,
    ModelsUploadBinaryRecordRequest,
    ModelsUploadBinaryRecordResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserFilesResource:
    """Public user-files endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_public_by_key(
        self,
        *,
        key: str,
        body: ModelsBulkUserIDsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerBinaryRecordResponse]:
        """Retrieves public binary records for players in bulk

        Retrieves a public binary record for up to 20 players by user ID. The response includes only records with `is_public=true`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/bulk/binaries/{key}/public"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerBinaryRecordResponse.from_dict)

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerBinaryRecordsResponse]:
        """Lists my binary records

        Lists the current user's binary records in the namespace. Supports pagination using `offset` and `limit`.

        Required client scope: social

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            query: Query, search player records by key
            tags: Filter list by tags, max 5 tags per request
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/me/binaries"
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
        return parse(response.ok, ModelsListPlayerBinaryRecordsResponse.from_dict)

    async def bulk_get_my(
        self,
        *,
        body: ModelsBulkGetPlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerBinaryRecordResponse]:
        """Retrieves binary records for the current user in bulk

        Retrieves up to 20 binary records for the current user by key in a single request.

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/me/binaries/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerBinaryRecordResponse.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: ModelsPublicPlayerBinaryRecordCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Creates a player binary record

        Creates a player binary record with an associated file. The `key` must start and end with a letter or number, may contain hyphens, underscores, and dots as separators (not consecutive), and must not contain spaces. Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)

    async def list_public(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerBinaryRecordsResponse]:
        """Lists another player's public binary records

        Lists the public binary records of the specified player. The response includes only records with `is_public=true`. Supports pagination using `offset` and `limit`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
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
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/public"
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
        return parse(response.ok, ModelsListPlayerBinaryRecordsResponse.from_dict)

    async def bulk_get_public(
        self,
        *,
        user_id: str,
        body: ModelsBulkGetPlayerRecordsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetPlayerBinaryRecordResponse]:
        """Retrieves public binary records for a player in bulk

        Retrieves up to 20 public binary records for the specified player by key in a single request.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/public/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetPlayerBinaryRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Retrieves a player binary record

        Returns a player binary record by its key.

        **Private Record**: Only the user who owns the record can retrieve it.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Updates a player binary record file

        Updates a player binary record file by its key.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}"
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
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player binary record

        Deletes a player binary record by its key. Only the player who owns the record can delete it.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}"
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

    async def update_metadata(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerBinaryRecordMetadataPublicRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Updates the metadata of a player binary record

        Updates a player binary record's metadata by its key.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}/metadata"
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
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsUploadBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Generates a presigned URL for uploading a player binary record

        Request presigned URL to upload the binary record to s3.

        Other detail info:

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}/presigned"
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
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)

    async def get_public(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Retrieves a player's public binary record

        Retrieves a single public binary record of the specified player. Only records with `is_public=true` are accessible.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLIC:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/users/{userId}/binaries/{key}/public"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)


class AdminUserFilesResource:
    """Admin user-files endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        tags: list[str] | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPlayerBinaryRecordsResponse]:
        """Lists player binary records

        Lists player binary records for a user in the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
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
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries"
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
        return parse(response.ok, ModelsListPlayerBinaryRecordsResponse.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: ModelsPlayerBinaryRecordCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Creates a player binary record

        Creates a player binary record for the specified user.

        The record key must start and end with a letter or number, may contain letters, numbers, hyphens (`-`), underscores (`_`), and dots (`.`), and must not contain spaces or consecutive separators.

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Retrieves a player binary record by key

        Get a player binary record by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the player binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Updates a player binary record file

        Updates a player binary record file by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries/{key}"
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
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a player binary record

        Delete a player binary record.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the player binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries/{key}"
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

    async def update_metadata(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsPlayerBinaryRecordMetadataRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayerBinaryRecordResponse]:
        """Updates player binary record metadata

        Updates a player binary record's metadata by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries/{key}/metadata"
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
        return parse(response.ok, ModelsPlayerBinaryRecordResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        key: str,
        user_id: str,
        body: ModelsUploadBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Generates a presigned URL for uploading a player binary record

        Request presigned URL to upload the binary record to s3.

        Other detail info:

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the player binary record.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/users/{userId}/binaries/{key}/presigned"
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
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)
