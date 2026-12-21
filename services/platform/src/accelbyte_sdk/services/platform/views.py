# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FullViewInfo,
    ListViewInfo,
    ViewCreate,
    ViewInfo,
    ViewUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ViewsResource:
    """Public views endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        language: str | None = None,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ViewInfo]]:
        """Lists all views for a user

        Lists all store views available to a user. Users with PREVIEW permission can view draft views.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STORE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            language: Language code for localized content.
            store_id: Store to retrieve views from; defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/views"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ViewInfo.from_dict(x) for x in d])


class AdminViewsResource:
    """Admin views endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[ListViewInfo]]:
        """Lists all views in a store

        Lists all views in the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/views"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [ListViewInfo.from_dict(x) for x in d])

    async def create(
        self,
        *,
        body: ViewCreate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullViewInfo]:
        """Creates a view

        Creates a view in the specified store. Localization key restrictions: keys cannot contain '.' (e.g., 'data.2') or start with '$' (e.g., '$data').

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store to add the view to. Defaults to the draft store.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/views"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullViewInfo.from_dict)

    async def get(
        self,
        *,
        view_id: str,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullViewInfo]:
        """Retrieves a view

        Retrieves a view by its identifier.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            view_id: View identifier.
            store_id: Store to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/views/{viewId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("viewId", view_id)
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullViewInfo.from_dict)

    async def update(
        self,
        *,
        view_id: str,
        body: ViewUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullViewInfo]:
        """Updates a view

        Updates a view. Localization key restrictions: keys cannot contain '.' (e.g., 'data.2') or start with '$' (e.g., '$data').

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            view_id: View identifier.
            store_id: Store containing the view. Defaults to the draft store.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/views/{viewId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("viewId", view_id)
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullViewInfo.from_dict)

    async def delete(
        self,
        *,
        view_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a view

        Deletes a view and all its related sections.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [DELETE]

        Args:
            namespace: Game namespace
            view_id: View identifier.
            store_id: Store containing the view. Defaults to the draft store.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/views/{viewId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("viewId", view_id)
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
