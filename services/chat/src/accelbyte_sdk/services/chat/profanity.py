# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.file_part import FilePart
from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsDictionary,
    ModelsDictionaryExport,
    ModelsDictionaryGroup,
    ModelsDictionaryImportResult,
    ModelsDictionaryInsertBulkRequest,
    ModelsDictionaryInsertRequest,
    ModelsDictionaryQueryResult,
    ModelsDictionaryUpdateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminProfanityResource:
    """Admin profanity endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def query(
        self,
        *,
        filter_mask: str | None = None,
        include_children: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        parent_id: str | None = None,
        start_with: str | None = None,
        word_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsDictionaryQueryResult]:
        """Queries the profanity word dictionary

        Queries the profanity word dictionary for a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [READ]

        Args:
            namespace: Game namespace
            filter_mask: Glob pattern to filter words by.
            include_children: Include false positives and false negatives
            limit: Number of results to return
            offset: Number of results to skip for pagination
            parent_id: Parent ID of the word
            start_with: Word start with
            word_type: The word classification. Valid values: PROFANITY, FALSEPOSITIVE, FALSENEGATIVE.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if filter_mask is not None:
            builder = builder.with_query_param("filterMask", filter_mask)
        if include_children is not None:
            builder = builder.with_query_param("includeChildren", include_children)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if parent_id is not None:
            builder = builder.with_query_param("parentId", parent_id)
        if start_with is not None:
            builder = builder.with_query_param("startWith", start_with)
        if word_type is not None:
            builder = builder.with_query_param("wordType", word_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDictionaryQueryResult.from_dict)

    async def create(
        self,
        *,
        body: ModelsDictionaryInsertRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsDictionary]:
        """Adds a profanity word to the namespace dictionary

        Insert new word for profanity censor

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDictionary.from_dict)

    async def bulk_create(
        self,
        *,
        body: ModelsDictionaryInsertBulkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Adds profanity words to the namespace dictionary in bulk

        Bulk insert new word for profanity censor

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def export(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsDictionaryExport]:
        """Exports profanity words from the dictionary

        Export profanity words

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/export"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDictionaryExport.from_dict)

    async def list_groups(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelsDictionaryGroup]]:
        """Lists profanity word groups

        Lists profanity word groups for a namespace. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/group"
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
        return parse(
            response.ok, lambda d: [ModelsDictionaryGroup.from_dict(x) for x in d]
        )

    async def import_(
        self,
        *,
        file: FilePart,
        action: str | None = None,
        show_result: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsDictionaryImportResult]:
        """Imports profanity words from a file

        Import profanity words

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [CREATE]

        Args:
            namespace: Game namespace
            action: Conflict resolution strategy for duplicate words. Valid values: REPLACE (update existing), FULLREPLACE (replace all and remove non-imported), LEAVEOUT (skip duplicates).
            show_result: When true, returns the list of imported words in the response.
            file: The profanity word list file to import.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/import"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if action is not None:
            builder = builder.with_query_param("action", action)
        if show_result is not None:
            builder = builder.with_query_param("showResult", show_result)
        builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDictionaryImportResult.from_dict)

    async def update(
        self,
        *,
        id_: str,
        body: ModelsDictionaryUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsDictionary]:
        """Updates a profanity word in the dictionary

        Update profanity word

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [UPDATE]

        Args:
            id_: Id of the dictionary
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDictionary.from_dict)

    async def delete(
        self,
        *,
        id_: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a profanity word from the dictionary

        Delete profanity words.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHAT:PROFANITY [DELETE]

        Args:
            id_: Id of the dictionary
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/chat/v1/admin/profanity/namespaces/{namespace}/dictionary/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
