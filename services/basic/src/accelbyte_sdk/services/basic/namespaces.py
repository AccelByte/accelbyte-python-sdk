# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    NamespaceContext,
    NamespaceCreate,
    NamespaceInfo,
    NamespacePublisherInfo,
    NamespaceSimpleInfo,
    NamespaceStatusUpdate,
    NamespaceTestingFlagUpdate,
    NamespaceUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class NamespacesResource:
    """Public namespaces endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        active_only: bool | None = None,
    ) -> Result[list[NamespaceInfo]]:
        """Retrieves all namespaces

        Retrieves all game namespaces. Use the `activeOnly` query parameter to filter results to active namespaces only.

        Args:
            active_only: Only retrieves active namespaces
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/basic/v1/public/namespaces")
            .with_bearer_token()
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [NamespaceInfo.from_dict(x) for x in d])

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[NamespaceSimpleInfo]:
        """Retrieves namespace info

        Retrieves information about the specified namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/basic/v1/public/namespaces/{namespace}"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceSimpleInfo.from_dict)

    async def list_publisher(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[NamespacePublisherInfo]:
        """Retrieves publisher namespace info for a namespace

        Retrieves information about the publisher namespace associated with the specified namespace.

        Required permission: NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/publisher"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespacePublisherInfo.from_dict)


class AdminNamespacesResource:
    """Admin namespaces endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        active_only: bool | None = None,
        is_testing: bool | None = None,
    ) -> Result[list[NamespaceInfo]]:
        """Retrieves all namespaces

        Retrieves all game namespaces. Use the `activeOnly` query parameter to filter results to active namespaces only.

        Required permission: ADMIN:NAMESPACE [READ]

        Args:
            active_only: Only retrieves active namespaces
            is_testing: filter namespaces by testing flag (true, false, or empty for all)
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/basic/v1/admin/namespaces")
            .with_bearer_token()
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if is_testing is not None:
            builder = builder.with_query_param("isTesting", is_testing)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [NamespaceInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        body: NamespaceCreate | dict[str, Any] | None = None,
    ) -> Result[NamespaceInfo]:
        """Creates a namespace

        Creates a new namespace, enabled by default. In multi-tenant mode, AccelByte fills `parentNamespace` automatically: studio or publisher tokens use the requester's namespace, game tokens use the studio namespace. The operation also creates an OAuth client and returns its ID. `displayName` rules: alphanumeric characters (upper and lowercase) and the special characters `'`, `,`, `.`, `-`. Must start and end with an alphanumeric character. Spaces and special characters cannot appear consecutively.

        Required permission: ADMIN:NAMESPACE [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/basic/v1/admin/namespaces")
            .with_bearer_token()
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)

    async def get(
        self,
        *,
        active_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[NamespaceInfo]:
        """Retrieves a namespace

        Retrieves the specified namespace. In multi-tenant mode, the response includes the `parentNamespace` field.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
            active_only: Only retrieves active namespaces
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/basic/v1/admin/namespaces/{namespace}")
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[NamespaceInfo]:
        """Deletes a namespace

        Deletes the specified namespace and returns its details.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/basic/v1/admin/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)

    async def update(
        self,
        *,
        body: NamespaceUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[NamespaceInfo]:
        """Updates namespace basic info

        Updates the display name of the specified namespace. `displayName` rules: alphanumeric characters (upper and lowercase) and the special characters `'`, `,`, `.`, `-`. Must start and end with an alphanumeric character. Spaces and special characters cannot appear consecutively.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/basic"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)

    async def list_children(
        self,
        *,
        active_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[NamespaceInfo]]:
        """Retrieves child namespaces

        Retrieves the child namespaces of the specified namespace. Publisher namespaces return their studio namespaces; studio namespaces return their game namespaces. Use the `activeOnly` parameter to filter results to active namespaces only.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
            active_only: Only retrieves active namespaces
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/child"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [NamespaceInfo.from_dict(x) for x in d])

    async def get_context(
        self,
        *,
        refresh_on_cache_miss: bool | None = None,
        namespace: str | None = None,
    ) -> Result[NamespaceContext]:
        """Retrieves context of namespace

        Retrieves contextual metadata for the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
            refresh_on_cache_miss: Whether to refresh the context when absent from the cache.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/context"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if refresh_on_cache_miss is not None:
            builder = builder.with_query_param(
                "refreshOnCacheMiss", refresh_on_cache_miss
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceContext.from_dict)

    async def list_games(
        self,
        *,
        active_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[NamespaceInfo]]:
        """Retrieves game namespaces

        Retrieves game namespaces. In multi-tenant mode, a super admin namespace returns all game namespaces across its studio namespaces. Use `activeOnly` to filter results to active namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
            active_only: Only retrieves active namespaces
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/game"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [NamespaceInfo.from_dict(x) for x in d])

    async def list_publisher(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[NamespacePublisherInfo]:
        """Retrieves publisher namespace info for a namespace

        Retrieves information about the publisher namespace associated with the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/publisher"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespacePublisherInfo.from_dict)

    async def update_status(
        self,
        *,
        body: NamespaceStatusUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[NamespaceInfo]:
        """Updates the active status of a namespace

        Changes the status of the specified namespace to `ACTIVE` or `INACTIVE`.

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)

    async def update_testing_flag(
        self,
        *,
        body: NamespaceTestingFlagUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[NamespaceInfo]:
        """Update namespace testing flag

        Update namespace testing flag.&lt;br&gt;In multi-tenant mode, this is only applicable for studio namespaces, not game namespaces.&lt;br&gt;Other detail info: &lt;ul&gt;&lt;li&gt;&lt;i&gt;Returns&lt;/i&gt;: updated namespace&lt;/li&gt;&lt;/ul&gt;

        Required permission: ADMIN:NAMESPACE:{namespace}:NAMESPACE:TESTINGFLAG [UPDATE]

        Args:
            namespace: namespace, only accept alphabet and numeric
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/testingFlag"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, NamespaceInfo.from_dict)
