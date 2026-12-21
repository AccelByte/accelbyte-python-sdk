# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FullSectionInfo,
    SectionCreate,
    SectionInfo,
    SectionPagingSlicedResult,
    SectionUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SectionsResource:
    """Public sections endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_active(
        self,
        *,
        user_id: str,
        auto_calc_estimated_price: bool | None = None,
        language: str | None = None,
        region: str | None = None,
        store_id: str | None = None,
        view_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[SectionInfo]]:
        """Lists active section contents

        Lists active section contents for a user. Users with PREVIEW permission can view draft sections.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:STORE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            auto_calc_estimated_price: Whether to include estimated prices for items in the sections.
            language: Language code for localized content.
            region: Region code for regional pricing.
            store_id: Store to retrieve sections from; defaults to the published store.
            view_id: View ID to filter sections by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/sections"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if auto_calc_estimated_price is not None:
            builder = builder.with_query_param(
                "autoCalcEstimatedPrice", auto_calc_estimated_price
            )
        if language is not None:
            builder = builder.with_query_param("language", language)
        if region is not None:
            builder = builder.with_query_param("region", region)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if view_id is not None:
            builder = builder.with_query_param("viewId", view_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: [SectionInfo.from_dict(x) for x in d])


class AdminSectionsResource:
    """Admin sections endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        end: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        start: str | None = None,
        store_id: str | None = None,
        view_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[SectionPagingSlicedResult]:
        """Lists sections in a namespace

        Lists sections in the namespace. Returns paginated results using offset and limit.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            end: Section active range time end, using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            limit: Number of results to return
            offset: Number of results to skip for pagination
            start: Section active range time start , using ISO 8601 format e.g. yyyy-MM-dd'T'HH:mm:ssZZ
            store_id: Store identifier to query. Defaults to the published store.
            view_id: View identifier to filter sections by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end is not None:
            builder = builder.with_query_param("end", end)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if start is not None:
            builder = builder.with_query_param("start", start)
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        if view_id is not None:
            builder = builder.with_query_param("viewId", view_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, SectionPagingSlicedResult.from_dict)

    async def create(
        self,
        *,
        body: SectionCreate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullSectionInfo]:
        """Creates a section

        Creates a section in the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [CREATE]

        Args:
            namespace: Game namespace
            store_id: Store to create the section in. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullSectionInfo.from_dict)

    async def delete_expired(
        self,
        *,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Purges expired sections from a store

        Purges all expired sections from the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [DELETE]

        Args:
            namespace: Game namespace
            store_id: Store identifier to purge expired sections from.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections/purge/expired"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        section_id: str,
        store_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[FullSectionInfo]:
        """Retrieves a section by identifier

        Retrieves a section from the specified store.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [READ]

        Args:
            namespace: Game namespace
            section_id: Section identifier to retrieve.
            store_id: Store identifier to query. Defaults to the published store.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections/{sectionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sectionId", section_id)
        )
        if store_id is not None:
            builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullSectionInfo.from_dict)

    async def update(
        self,
        *,
        section_id: str,
        body: SectionUpdate | dict[str, Any],
        store_id: str,
        namespace: str | None = None,
    ) -> Result[FullSectionInfo]:
        """Updates a section

        Updates a section in the specified store. Extension and localization keys cannot use '.' in their name or '$' as a prefix.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [UPDATE]

        Args:
            namespace: Game namespace
            section_id: Section identifier to update.
            store_id: Store identifier where the section resides.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections/{sectionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sectionId", section_id)
            .with_json_body(to_json(body))
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FullSectionInfo.from_dict)

    async def delete(
        self,
        *,
        section_id: str,
        store_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a section permanently

        Deletes the specified section permanently.

        Required permission: ADMIN:NAMESPACE:{namespace}:STORE [DELETE]

        Args:
            namespace: Game namespace
            section_id: Section identifier to delete.
            store_id: Store identifier where the section resides.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/sections/{sectionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sectionId", section_id)
        )
        builder = builder.with_query_param("storeId", store_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
