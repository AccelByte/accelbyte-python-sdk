# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAddDownloadCountResponse,
    ModelsContentLikeRequest,
    ModelsContentLikeResponse,
    ModelsPaginatedContentDownloaderResponse,
    ModelsPaginatedContentDownloadResponseV1,
    ModelsPaginatedContentLikersResponse,
    ModelsPaginatedCreatorOverviewResponse,
    ModelsUserFollowRequest,
    ModelsUserFollowResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class EngagementsResource:
    """Public engagements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_content_followed(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists contents from followed creators

        Lists content from users the current user follows. Use `limit` and `offset` to paginate results.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/followed"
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
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def list_liked(
        self,
        *,
        isofficial: bool | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        subtype: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists liked contents

        Lists UGC content liked by the current user. Supports advanced tag filtering with `&` (AND) and `|` (OR) operators and parentheses for priority; for example, `tags=red&(animal|wild)`. AND takes precedence over OR when parentheses are absent. Operands may be alphanumeric, underscore `_`, or dash `-`; operators are `&`, `|`, `(`, `)`. Tag values must be URL-encoded. Use `limit` and `offset` to paginate results.

        Args:
            namespace: Game namespace
            isofficial: Filter content by official or community
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: name,download,like,date. default=date
            subtype: Content subtype to filter by.
            tags: Content tags to filter by.
            type_: Content type to filter by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/liked"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if isofficial is not None:
            builder = builder.with_query_param("isofficial", isofficial)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if orderby is not None:
            builder = builder.with_query_param("orderby", orderby)
        if sortby is not None:
            builder = builder.with_query_param("sortby", sortby)
        if subtype is not None:
            builder = builder.with_query_param("subtype", subtype)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def set_download_count_v1(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsAddDownloadCountResponse]:
        """Adds a unique download count to a content entry

        Records a unique download event for the specified content.

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        warnings.warn(
            "set_download_count_v1 is deprecated: use set_download_count() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/{contentId}/downloadcount"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAddDownloadCountResponse.from_dict)

    async def like_v1(
        self,
        *,
        content_id: str,
        body: ModelsContentLikeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsContentLikeResponse]:
        """Updates the like status for a content entry

        Updates the like or unlike state for the specified content.

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        warnings.warn(
            "like_v1 is deprecated: use like() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/{contentId}/like"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentLikeResponse.from_dict)

    async def list_creators_followed(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedCreatorOverviewResponse]:
        """Lists followed creators

        Lists users followed by the current user. Use `limit` and `offset` to paginate results.

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/followed"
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
        return parse(response.ok, ModelsPaginatedCreatorOverviewResponse.from_dict)

    async def follow(
        self,
        *,
        user_id: str,
        body: ModelsUserFollowRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUserFollowResponse]:
        """Updates the follow status for a user

        Requires valid user token

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/follow"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserFollowResponse.from_dict)

    async def list_followers(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedCreatorOverviewResponse]:
        """Lists followers of a user

        Lists users who follow the specified creator. Supports offset-based pagination using the offset and limit parameters.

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
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/followers"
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
        return parse(response.ok, ModelsPaginatedCreatorOverviewResponse.from_dict)

    async def list_followed(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedCreatorOverviewResponse]:
        """Lists users followed by a user

        Lists users that the specified user follows. Supports offset-based pagination using the offset and limit parameters.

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
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/following"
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
        return parse(response.ok, ModelsPaginatedCreatorOverviewResponse.from_dict)

    async def set_download_count(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsAddDownloadCountResponse]:
        """Adds a download count to a content entry

        Increments the download count for a content entry.

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/{contentId}/downloadcount"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsAddDownloadCountResponse.from_dict)

    async def list_downloaders(
        self,
        *,
        content_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloaderResponse]:
        """Lists users who downloaded a content entry

        Lists users who have downloaded the content using the v2 operation. Supports offset-based pagination using the offset and limit parameters.

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort the result.    available value: - *createdTime* - *createdTime:desc* - *createdTime:asc*
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/{contentId}/downloader"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloaderResponse.from_dict)

    async def list_likers(
        self,
        *,
        content_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentLikersResponse]:
        """Lists users who have liked a content entry

        Lists users who have liked the content using the v2 operation. Supports offset-based pagination using the offset and limit parameters.

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Sort order of query result available value:  - *createdTime* - *createdTime:desc* - *createdTime:asc*
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/{contentId}/like"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentLikersResponse.from_dict)

    async def like(
        self,
        *,
        content_id: str,
        body: ModelsContentLikeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsContentLikeResponse]:
        """Updates the like status for a content entry

        Updates the like status for a content entry. Set to true to like or false to unlike.

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/{contentId}/like"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentLikeResponse.from_dict)
