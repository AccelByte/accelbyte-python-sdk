# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RestapiAdminAllReasonsResponse,
    RestapiAdminReasonListResponse,
    RestapiAdminReasonResponse,
    RestapiCreateReasonGroupRequest,
    RestapiCreateReasonRequest,
    RestapiPublicReasonListResponse,
    RestapiReasonGroupListResponse,
    RestapiReasonGroupResponse,
    RestapiUnusedReasonListResponse,
    RestapiUpdateReasonGroupRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ReasonsResource:
    """Public reasons endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_groups(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiReasonGroupListResponse]:
        """Lists reason groups for a namespace

        Lists reason groups by ID and title for the specified namespace. Supports offset/limit pagination.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/public/namespaces/{namespace}/reasonGroups"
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
        return parse(response.ok, RestapiReasonGroupListResponse.from_dict)

    async def list(
        self,
        *,
        group: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        title: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiPublicReasonListResponse]:
        """Lists reasons for a namespace

        Lists reasons for the specified namespace, optionally filtered by reason group or title. Supports offset/limit pagination.

        Args:
            namespace: Game namespace
            group: Query reasons under specified reason group
            limit: Number of results to return
            offset: Number of results to skip for pagination
            title: Query reason(s) by title
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/public/namespaces/{namespace}/reasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if group is not None:
            builder = builder.with_query_param("group", group)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if title is not None:
            builder = builder.with_query_param("title", title)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiPublicReasonListResponse.from_dict)


class AdminReasonsResource:
    """Admin reasons endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_groups(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiReasonGroupListResponse]:
        """Lists reason groups in a namespace

        Lists reason groups for a namespace, returning each group's ID and title. Supports offset/limit pagination. To retrieve the reasons within a group, call the get reason group operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasonGroups"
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
        return parse(response.ok, RestapiReasonGroupListResponse.from_dict)

    async def create_group(
        self,
        *,
        body: RestapiCreateReasonGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiReasonGroupResponse]:
        """Creates a reason group

        Creates a reason group to make querying reasons easier. Reasons can then be queried by specifying the group title. Group titles are case-insensitive — you cannot create a group titled **reason** if one already exists titled **Reason**.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasonGroups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiReasonGroupResponse.from_dict)

    async def get_group(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[RestapiReasonGroupResponse]:
        """Retrieves a reason group by ID

        Retrieves a reason group and its associated reasons by ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            group_id: Reason group ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasonGroups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiReasonGroupResponse.from_dict)

    async def delete_group(
        self,
        *,
        group_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a reason group

        Deletes the reason group with the specified ID from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [DELETE]

        Args:
            group_id: Reason group ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasonGroups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_group(
        self,
        *,
        group_id: str,
        body: RestapiUpdateReasonGroupRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiReasonGroupResponse]:
        """Updates a reason group

        Reason group titles are case-insensitive: you cannot create a group titled 'reason' if one titled 'Reason' already exists. When updating without reason IDs, the group retains its current reasons.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [UPDATE]

        Args:
            group_id: Reason group ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasonGroups/{groupId}"
            )
            .with_bearer_token()
            .with_path_param("groupId", group_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiReasonGroupResponse.from_dict)

    async def list(
        self,
        *,
        group: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        title: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiAdminReasonListResponse]:
        """Lists reasons in a namespace

        Lists reasons for a namespace with offset/limit pagination. Filter results by reason group title or reason title.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            namespace: Game namespace
            group: Query reasons under specified reason group
            limit: Number of results to return
            offset: Number of results to skip for pagination
            title: Query reason(s) by title
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if group is not None:
            builder = builder.with_query_param("group", group)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if title is not None:
            builder = builder.with_query_param("title", title)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiAdminReasonListResponse.from_dict)

    async def create(
        self,
        *,
        body: RestapiCreateReasonRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiAdminReasonResponse]:
        """Creates a report reason

        Creates a report reason that users can select when submitting a report.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiAdminReasonResponse.from_dict)

    async def list_all(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[RestapiAdminAllReasonsResponse]:
        """Retrieves all reasons without pagination

        Returns all reasons in the namespace in a single response, without pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons/all"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiAdminAllReasonsResponse.from_dict)

    async def list_unused(
        self,
        *,
        category: str,
        extension_category: str | None = None,
        namespace: str | None = None,
    ) -> Result[RestapiUnusedReasonListResponse]:
        """Lists reasons not used by any moderation rule

        Lists reasons in the namespace that are not assigned to any moderation rule.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            namespace: Game namespace
            extension_category: Extension category to further filter unused reasons.
            category: Report category to filter unused reasons for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons/unused"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if extension_category is not None:
            builder = builder.with_query_param("extensionCategory", extension_category)
        builder = builder.with_query_param("category", category)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiUnusedReasonListResponse.from_dict)

    async def get(
        self,
        *,
        reason_id: str,
        namespace: str | None = None,
    ) -> Result[RestapiAdminReasonResponse]:
        """Retrieves a single report reason

        Retrieves the report reason with the specified ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [READ]

        Args:
            namespace: Game namespace
            reason_id: Report reason ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons/{reasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("reasonId", reason_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiAdminReasonResponse.from_dict)

    async def delete(
        self,
        *,
        reason_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a report reason

        Deletes the report reason with the specified ID from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [DELETE]

        Args:
            namespace: Game namespace
            reason_id: Report reason ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons/{reasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("reasonId", reason_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        reason_id: str,
        body: RestapiCreateReasonRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[RestapiAdminReasonResponse]:
        """Updates a report reason

        Updates the report reason with the specified ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:REASON [UPDATE]

        Args:
            namespace: Game namespace
            reason_id: Report reason ID.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/reporting/v1/admin/namespaces/{namespace}/reasons/{reasonId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("reasonId", reason_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RestapiAdminReasonResponse.from_dict)
