# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsCreateGroupRequest,
    ModelsCreateGroupResponse,
    ModelsPaginatedContentDownloadResponse,
    ModelsPaginatedContentDownloadResponseV1,
    ModelsPaginatedGroupResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GroupsResource:
    """Public groups endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGroupResponse]:
        """Lists all groups for a user

        Get user groups paginated

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGroupResponse.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: ModelsCreateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Creates a content group for a user

        Create group

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Retrieves a content group for a user

        Get user groups by group ID

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def update(
        self,
        *,
        group_id: str,
        user_id: str,
        body: ModelsCreateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Updates a content group for a user

        Replace group name and contents with new ones

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [UPDATE]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def delete(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content group for a user

        Delete user group by group ID

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [DELETE]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_content_v1(
        self,
        *,
        group_id: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists content in a group (legacy)

        Lists content entries belonging to a group. Supports offset-based pagination using the offset and limit parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_content_v1 is deprecated: use list_content() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def list_content(
        self,
        *,
        group_id: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content entries belonging to a group

        Lists content entries belonging to a group. Supports offset-based pagination using the offset and limit parameters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)


class AdminGroupsResource:
    """Admin groups endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGroupResponse]:
        """Lists all user groups in a namespace

        Get user group paginated

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups"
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
        return parse(response.ok, ModelsPaginatedGroupResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelsCreateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Creates a group in the namespace

        Create group

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def get(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Retrieves a specific user group by ID

        Get user group by group ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            group_id: Unique identifier of the group.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def update(
        self,
        *,
        group_id: str,
        body: ModelsCreateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Updates a group by replacing its name and contents

        Replace group name and contents with new ones.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [UPDATE]

        Args:
            group_id: Unique identifier of the group to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def delete(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a group by ID

        Delete group by group ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [DELETE]

        Args:
            group_id: Unique identifier of the group to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_content_v1(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists contents belonging to a group (legacy)

        Lists contents belonging to the specified group. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier of the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_content_v1 is deprecated: use list_content() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def list_user(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedGroupResponse]:
        """Lists all groups for a user

        Get user group paginated

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/groups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedGroupResponse.from_dict)

    async def get_user(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Retrieves a specific group for a user

        Get user group by group ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [READ]

        Args:
            group_id: Unique identifier of the group.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def update_user(
        self,
        *,
        group_id: str,
        user_id: str,
        body: ModelsCreateGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateGroupResponse]:
        """Updates a group for a user

        Replace group name and contents with new ones.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [UPDATE]

        Args:
            group_id: Unique identifier of the group to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateGroupResponse.from_dict)

    async def delete_user(
        self,
        *,
        group_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a group for a user

        Delete group

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENTGROUP [DELETE]

        Args:
            group_id: Unique identifier of the group to delete.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_contents_user(
        self,
        *,
        group_id: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists contents belonging to a group for a user (legacy)

        Lists contents belonging to the specified group for a user. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier of the group.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def list_content(
        self,
        *,
        group_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content in a group

        Lists content entries belonging to a group. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def list_content_user(
        self,
        *,
        group_id: str,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content in a group for a user

        Lists content entries belonging to a group. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            group_id: Unique identifier for the group.
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/groups/{groupId}/contents"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)
