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
    ModelsBulkGetGameBinaryRecordResponse,
    ModelsBulkGetGameRecordRequest,
    ModelsGameBinaryRecordAdminResponse,
    ModelsGameBinaryRecordCreate,
    ModelsGameBinaryRecordMetadataRequest,
    ModelsGameBinaryRecordResponse,
    ModelsListGameBinaryRecordsAdminResponse,
    ModelsListGameBinaryRecordsResponse,
    ModelsPublicGameBinaryRecordCreate,
    ModelsUploadBinaryRecordRequest,
    ModelsUploadBinaryRecordResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GameFilesResource:
    """Public game-files endpoints."""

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
    ) -> Result[ModelsListGameBinaryRecordsResponse]:
        """Lists game binary records

        Lists game binary records in the namespace. Supports pagination using `offset` and `limit`, and filtering by tag or key substring using `tags` and `query`.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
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
                + "/cloudsave/v1/namespaces/{namespace}/binaries"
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
        return parse(response.ok, ModelsListGameBinaryRecordsResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsPublicGameBinaryRecordCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Creates a game binary record

        Creates a game binary record with an associated file. The `key` must start and end with a letter or number, may contain hyphens, underscores, and dots as separators (not consecutive), and must not contain spaces. Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelsBulkGetGameRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsBulkGetGameBinaryRecordResponse]:
        """Retrieves game binary records in bulk

        Retrieves up to 20 game binary records by key in a single request.

        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsBulkGetGameBinaryRecordResponse.from_dict)

    async def get(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[ModelsGameBinaryRecordResponse]:
        """Retrieves a game binary record

        Get a game binary record by its key.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameBinaryRecordResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameBinaryRecordResponse]:
        """Updates a game binary record file

        Updates a game binary record file by its key.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameBinaryRecordResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a game binary record

        Delete a game binary record.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_upload_url(
        self,
        *,
        key: str,
        body: ModelsUploadBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Generates a presigned URL for uploading a game binary record

        Request presigned URL to upload the binary record to s3.

        Other detail info:

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/namespaces/{namespace}/binaries/{key}/presigned"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)


class AdminGameFilesResource:
    """Admin game-files endpoints."""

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
    ) -> Result[ModelsListGameBinaryRecordsAdminResponse]:
        """Lists game binary records

        Lists game binary records for the specified namespace. Supports pagination using the `limit` and `offset` query parameters.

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
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries"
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
        return parse(response.ok, ModelsListGameBinaryRecordsAdminResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsGameBinaryRecordCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Creates a game binary record

        Creates a game binary record for the specified namespace.

        The record key must start and end with a letter or number, may contain letters, numbers, hyphens (`-`), underscores (`_`), and dots (`.`), and must not contain spaces or consecutive separators.

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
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
        namespace: str | None = None,
    ) -> Result[ModelsGameBinaryRecordAdminResponse]:
        """Retrieves a game binary record by key

        Get a game binary record by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [READ]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameBinaryRecordAdminResponse.from_dict)

    async def update(
        self,
        *,
        key: str,
        body: ModelsBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameBinaryRecordAdminResponse]:
        """Updates a game binary record file

        Updates a game binary record file by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameBinaryRecordAdminResponse.from_dict)

    async def delete(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a game binary record

        Delete a game binary record.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [DELETE]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_metadata(
        self,
        *,
        key: str,
        body: ModelsGameBinaryRecordMetadataRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGameBinaryRecordAdminResponse]:
        """Updates game binary record metadata

        Updates a game binary record's metadata by its key.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}/metadata"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGameBinaryRecordAdminResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        key: str,
        body: ModelsUploadBinaryRecordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUploadBinaryRecordResponse]:
        """Generates a presigned URL for uploading a game binary record

        Request presigned URL to upload the binary record to s3.

        Other detail info:

        Supported file types: jpeg, jpg, png, bmp, gif, mp3, webp, and bin.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [CREATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}/presigned"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUploadBinaryRecordResponse.from_dict)

    async def delete_ttl(
        self,
        *,
        key: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the TTL configuration for a game binary record

        Removes the TTL configuration for the specified game binary record. Once removed, the record will no longer expire automatically.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLOUDSAVE:RECORD [UPDATE]
        Required client scope: social

        Args:
            key: Unique key identifying the game binary record.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/cloudsave/v1/admin/namespaces/{namespace}/binaries/{key}/ttl"
            )
            .with_bearer_token()
            .with_path_param("key", key)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
