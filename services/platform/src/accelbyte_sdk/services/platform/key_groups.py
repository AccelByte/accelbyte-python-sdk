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
    BulkOperationResult,
    KeyGroupCreate,
    KeyGroupDynamicInfo,
    KeyGroupInfo,
    KeyGroupPagingSlicedResult,
    KeyGroupUpdate,
    KeyPagingSliceResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminKeyGroupsResource:
    """Admin key-groups endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[KeyGroupPagingSlicedResult]:
        """Queries key groups by name or tag

        Queries key groups in the namespace. Filters by name (fuzzy match) or tag. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Name filter for fuzzy match search.
            offset: Number of results to skip for pagination
            tag: Tag filter for key group search.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if tag is not None:
            builder = builder.with_query_param("tag", tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyGroupPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: KeyGroupCreate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[KeyGroupInfo]:
        """Creates a key group

        Create key group. Other detail info: Returns: created key group

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyGroupInfo.from_dict)

    async def get(
        self,
        *,
        key_group_id: str,
        namespace: str | None = None,
    ) -> Result[KeyGroupInfo]:
        """Retrieves a key group by identifier

        Get key group. Other detail info: Returns: key group info

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [READ]

        Args:
            key_group_id: Key group identifier to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups/{keyGroupId}"
            )
            .with_bearer_token()
            .with_path_param("keyGroupId", key_group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyGroupInfo.from_dict)

    async def update(
        self,
        *,
        key_group_id: str,
        body: KeyGroupUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[KeyGroupInfo]:
        """Updates a key group

        Update key group. Other detail info: Returns: updated key group

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [UPDATE]

        Args:
            key_group_id: Key group identifier to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups/{keyGroupId}"
            )
            .with_bearer_token()
            .with_path_param("keyGroupId", key_group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyGroupInfo.from_dict)

    async def get_dynamic(
        self,
        *,
        key_group_id: str,
        namespace: str | None = None,
    ) -> Result[KeyGroupDynamicInfo]:
        """Retrieves dynamic data for a key group

        Get key group dynamic. Other detail info: Returns: key group info

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [READ]

        Args:
            key_group_id: Key group identifier to retrieve dynamic data for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups/{keyGroupId}/dynamic"
            )
            .with_bearer_token()
            .with_path_param("keyGroupId", key_group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyGroupDynamicInfo.from_dict)

    async def list_keys(
        self,
        *,
        key_group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[KeyPagingSliceResult]:
        """Lists keys in a key group

        Lists keys in the key group. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [READ]

        Args:
            key_group_id: Key group identifier to list keys for.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            status: Key status filter (e.g., ACTIVE, ACQUIRED).
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups/{keyGroupId}/keys"
            )
            .with_bearer_token()
            .with_path_param("keyGroupId", key_group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, KeyPagingSliceResult.from_dict)

    async def upload_keys(
        self,
        *,
        key_group_id: str,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[BulkOperationResult]:
        """Uploads keys from a CSV file to a key group

        Uploads keys in CSV format to the specified key group.

        Required permission: ADMIN:NAMESPACE:{namespace}:KEYGROUP [UPDATE]

        Args:
            key_group_id: Key group identifier to upload keys to.
            namespace: Game namespace
            file: CSV file containing keys to upload.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/keygroups/{keyGroupId}/keys"
            )
            .with_bearer_token()
            .with_path_param("keyGroupId", key_group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, BulkOperationResult.from_dict)
