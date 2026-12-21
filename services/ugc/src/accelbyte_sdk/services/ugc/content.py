# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsAdminContentRequest,
    ModelsAdminGetContentBulkRequest,
    ModelsAdminUpdateContentRequest,
    ModelsAdminUpdateContentRequestV1,
    ModelsContentDownloadResponse,
    ModelsContentDownloadResponseV1,
    ModelsContentRequest,
    ModelsCopyContentRequest,
    ModelsCreateContentRequestS3,
    ModelsCreateContentResponse,
    ModelsCreateContentResponseV1,
    ModelsCreateScreenshotRequest,
    ModelsCreateScreenshotResponse,
    ModelsGenerateContentUploadURLRequest,
    ModelsGenerateContentUploadURLResponse,
    ModelsGetContentBulkByShareCodesRequest,
    ModelsGetContentPreviewResponse,
    ModelsHideContentRequest,
    ModelsListContentVersionsResponse,
    ModelsPaginatedContentDownloadResponse,
    ModelsPaginatedContentDownloadResponseV1,
    ModelsPublicCreateContentRequestS3,
    ModelsPublicGetContentBulkRequest,
    ModelsUpdateContentRequest,
    ModelsUpdateContentRequestV1,
    ModelsUpdateContentResponse,
    ModelsUpdateContentShareCodeRequest,
    ModelsUpdateFileLocationRequest,
    ModelsUpdateScreenshotRequest,
    ModelsUpdateScreenshotResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ContentResource:
    """Public content endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_channel_v1(
        self,
        *,
        channel_id: str,
        creator: str | None = None,
        ishidden: str | None = None,
        isofficial: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        subtype: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Searches contents within a channel

        Lists UGC content in the specified channel. Supports advanced tag filtering with `&` (AND) and `|` (OR) operators and parentheses for priority; for example, `tags=red&(animal|wild)`. AND takes precedence over OR when parentheses are absent. Operands may be alphanumeric, underscore `_`, or dash `-`; operators are `&`, `|`, `(`, `)`. Tag values must be URL-encoded. Use `limit` and `offset` to paginate results.

        Args:
            channel_id: Unique identifier of the channel to search within.
            namespace: Game namespace
            creator: Creator name
            ishidden: Set to true to list only hidden contents, false to list only non-hidden contents
            isofficial: Filter only official contents (boolean)
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: name,download,like,date,updatedTime. default=date
            subtype: Content subtype
            tags: Content tag. max number of tags: -1 tags (-1 means unlimited).
            type_: Content type
            user_id: AccelByte user ID
        """
        warnings.warn(
            "list_channel_v1 is deprecated: use list_channel() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/channels/{channelId}/contents"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if creator is not None:
            builder = builder.with_query_param("creator", creator)
        if ishidden is not None:
            builder = builder.with_query_param("ishidden", ishidden)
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
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def list_v1(
        self,
        *,
        creator: str | None = None,
        ishidden: str | None = None,
        isofficial: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        subtype: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Searches contents in a namespace

        Lists UGC content in the namespace. Accessible without a token or with a valid user token. Supports advanced tag filtering with `&` (AND) and `|` (OR) operators and parentheses for priority; for example, `tags=red&(animal|wild)`. AND takes precedence over OR when parentheses are absent. Operands may be alphanumeric, underscore `_`, or dash `-`; operators are `&`, `|`, `(`, `)`. Tag values must be URL-encoded. Use `limit` and `offset` to paginate results.

        Args:
            namespace: Game namespace
            creator: Creator name
            ishidden: Set to true to list only hidden contents, false to list only non-hidden contents
            isofficial: Filter only official contents (boolean)
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: name,download,like,date,updatedTime. default=date
            subtype: Content subtype
            tags: Content tag. max number of tags: -1 tags (-1 means unlimited).
            type_: Content type
            user_id: AccelByte user ID
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if creator is not None:
            builder = builder.with_query_param("creator", creator)
        if ishidden is not None:
            builder = builder.with_query_param("ishidden", ishidden)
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
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def bulk_get_v1(
        self,
        *,
        body: ModelsPublicGetContentBulkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponseV1]]:
        """Retrieves content entries by ID

        Retrieves up to 100 content entries by content ID. Accessible without a token or with a valid user token.

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_get_v1 is deprecated: use bulk_get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponseV1.from_dict(x) for x in d],
        )

    async def bulk_get_by_share_code_v1(
        self,
        *,
        body: ModelsGetContentBulkByShareCodesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponseV1]]:
        """Retrieves content entries by share code

        Retrieves up to 100 content entries by share code. Requires a valid user token.

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_get_by_share_code_v1 is deprecated: use bulk_get_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/sharecodes/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponseV1.from_dict(x) for x in d],
        )

    async def get_by_share_code_v1(
        self,
        *,
        share_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Retrieves a content entry by its sharecode

        Public user can access without token or if token specified, requires valid user token

        Args:
            namespace: Game namespace
            share_code: Content sharecode
        """
        warnings.warn(
            "get_by_share_code_v1 is deprecated: use get_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def get_v1(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Retrieves a content entry by ID

        Public user can access without token or if token specified, requires valid user token

        Args:
            content_id: Unique identifier of the content to retrieve.
            namespace: Game namespace
        """
        warnings.warn(
            "get_v1 is deprecated: use get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def get_preview(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetContentPreviewResponse]:
        """Retrieves the preview for a content entry

        Retrieves the preview for a UGC content entry. Preview is a legacy feature; use Screenshots for a better content preview experience.

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/contents/{contentId}/preview"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetContentPreviewResponse.from_dict)

    async def create_s3(
        self,
        *,
        channel_id: str,
        user_id: str,
        body: ModelsPublicCreateContentRequestS3 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Uploads UGC content to S3 for a user's channel

        Uploads UGC content to S3 for a user's channel. All fields except `payload`, `preview`, `tags`, `contentType`, and `customAttributes` are mandatory. The `contentType` field sets the Content-Type header for the S3 pre-signed URL upload; if omitted, the service uses `fileExtension`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def update_by_share_code_v1(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        body: ModelsUpdateContentRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates UGC content in S3 by sharecode

        Updates UGC content in S3 for a user's channel, identified by share code. All fields except `payload`, `preview`, `tags`, `contentType`, `updateContentFile`, `customAttributes`, and `shareCode` are mandatory. The `contentType` field sets the Content-Type header for the S3 pre-signed URL upload; if omitted, the service uses `fileExtension`. To update the content file, set `updateContentFile` to `true` and use the URL in `payloadURL.url` from the response.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to update.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_by_share_code_v1 is deprecated: use update_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def update_file(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateContentRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates UGC content in S3 for a user's channel

        Updates UGC content in S3 for a user's channel, identified by content ID. All fields except `payload`, `preview`, `tags`, `contentType`, `updateContentFile`, and `customAttributes` are mandatory. The `contentType` field sets the Content-Type header for the S3 pre-signed URL upload; if omitted, the service uses `fileExtension`. To update the content file, set `updateContentFile` to `true` and use the URL in `payloadURL.url` from the response.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def delete_by_share_code_v1(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry by sharecode

        Deletes a content entry for a user, identified by share code.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to delete.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_by_share_code_v1 is deprecated: use delete_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_v1(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry for a user

        Deletes a content entry for a user, identified by content ID.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_v1 is deprecated: use delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_share_code_v1(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateContentShareCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates the sharecode for a content entry

        Modifies the sharecode of a content entry. The shareCode must be at most 7 characters and may only contain: abcdefhkpqrstuxyz.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT:SHARECODE [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_share_code_v1 is deprecated: use update_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/sharecode"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def get_user_v1(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists content created by a user

        Lists UGC contents created by a user. Supports offset-based pagination using the offset and limit parameters. Accessible without a token; authenticated requests require read permission.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "get_user_v1 is deprecated: use get_user() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/contents"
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
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def update_screenshots_v1(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsUpdateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateScreenshotResponse]:
        """Updates screenshots for a content entry

        Updates screenshots for a content entry. Screenshot descriptions must not exceed 1024 characters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_screenshots_v1 is deprecated: use update_screenshots() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateScreenshotResponse.from_dict)

    async def generate_upload_url_v1(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsCreateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateScreenshotResponse]:
        """Uploads screenshots for a content entry

        Uploads screenshots for a content entry. All fields except `contentType` are mandatory. The `contentType` field sets the Content-Type header for the pre-signed URL upload; if omitted, the service uses `fileExtension`. Supported file extensions: `pjp`, `jpg`, `jpeg`, `jfif`, `bmp`, `png`. Screenshot descriptions must not exceed 1024 characters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "generate_upload_url_v1 is deprecated: use generate_upload_url() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateScreenshotResponse.from_dict)

    async def delete_screenshot_v1(
        self,
        *,
        content_id: str,
        screenshot_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a screenshot from a content entry

        Delete existing screenshot from a content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            screenshot_id: Unique identifier for the screenshot.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_screenshot_v1 is deprecated: use delete_screenshot() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots/{screenshotId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("screenshotId", screenshot_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_channel(
        self,
        *,
        channel_id: str,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content in a channel

        Lists content entries in a channel. Supports offset-based pagination using the offset and limit parameters. Accessible without a token; authenticated requests require a valid user token.

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            sort_by: Available values: 				- *createdTime* 				- *createdTime:desc* 				- *createdTime:asc* 				- *updatedTime* 				- *updatedTime:desc* 				- *updatedTime:asc*
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/channels/{channelId}/contents"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def list(
        self,
        *,
        is_official: bool | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        sub_type: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists public content in the namespace

        Lists public content across the namespace. Supports offset-based pagination using offset and limit. For advanced tag filtering, use & for AND, | for OR, and ( ) for grouping. Operator precedence: AND > OR. Allowed operand characters: alphanumeric, underscore, and dash. Tag values must be URL-encoded.

        Args:
            namespace: Game namespace
            is_official: Filter by is official
            limit: Number of results to return
            name: Filter by content name
            offset: Number of results to skip for pagination
            sort_by: Sort order of query result available value:  - *createdTime* - *createdTime:desc* - *createdTime:asc* - *download* - *download:desc*  - *download:asc* - *name*  - *name:desc*  - *name:asc* - *updatedTime* - *updatedTime:desc*  - *updatedTime:asc*
            sub_type: Filter by content subType
            tags: Content tag. max number of tags: -1 tags (-1 means unlimited).
            type_: Filter by content type
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_official is not None:
            builder = builder.with_query_param("isOfficial", is_official)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sub_type is not None:
            builder = builder.with_query_param("subType", sub_type)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelsPublicGetContentBulkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponse]]:
        """Retrieves content entries by ID

        Retrieves up to 100 content entries per request. Accessible without authentication; authenticated requests require a valid user token.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponse.from_dict(x) for x in d],
        )

    async def bulk_get_by_share_code(
        self,
        *,
        body: ModelsGetContentBulkByShareCodesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponse]]:
        """Retrieves content entries by share code

        Retrieves up to 100 content entries by sharecode per request. Requires a valid user token.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/sharecodes/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponse.from_dict(x) for x in d],
        )

    async def get_by_share_code(
        self,
        *,
        share_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponse]:
        """Retrieves content by sharecode

        Public user can access without token or if token specified, requires valid user token

        Args:
            namespace: Game namespace
            share_code: Content sharecode
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponse.from_dict)

    async def get(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponse]:
        """Retrieves a content entry by ID

        Public user can access without token or if token specified, requires valid user token

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponse.from_dict)

    async def create(
        self,
        *,
        channel_id: str,
        user_id: str,
        body: ModelsContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Creates content in a user's channel

        Create a new content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)

    async def update_by_share_code(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        body: ModelsUpdateContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Updates UGC content in S3 by sharecode

        Update content by share code

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to update.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)

    async def delete_by_share_code(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes content by sharecode

        Delete existing content by share code

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to delete.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry

        Delete existing content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates a content entry

        Update existing content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def update_file_location(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateFileLocationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates the file location for a content entry

        Commits the content file upload after generating an upload URL, updating the file location for the content entry.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/fileLocation"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def update_share_code(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateContentShareCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Updates the sharecode for a content entry

        Modifies the share code for a content entry. The operation requires explicit permission and defaults to disabled. The share code must be at most 7 characters, using only: abcdefhkpqrstuxyz.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT:SHARECODE [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/sharecode"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsGenerateContentUploadURLRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGenerateContentUploadURLResponse]:
        """Generates an upload URL for a content entry

        Generate content upload URL

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/uploadUrl"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGenerateContentUploadURLResponse.from_dict)

    async def get_user(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content created by a user

        Lists content created by a user. Accessible without authentication; authenticated requests require a valid user token. Supports offset-based pagination using the offset and limit parameters.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Available values: 			- *createdTime* 			- *createdTime:desc* 			- *createdTime:asc*
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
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
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def update_screenshots(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsUpdateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateScreenshotResponse]:
        """Updates screenshots for a content entry

        Updates the screenshot metadata for a content entry. The description field accepts up to 1024 characters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateScreenshotResponse.from_dict)

    async def generate_screenshot_upload_url(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsCreateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateScreenshotResponse]:
        """Creates screenshot upload URLs for a content entry

        Creates upload URLs for screenshots of a content entry. Omit *contentType* to let *fileExtension* determine the format. Supported extensions: pjp, jpg, jpeg, jfif, bmp, png. The description field accepts up to 1024 characters.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateScreenshotResponse.from_dict)

    async def delete_screenshot(
        self,
        *,
        content_id: str,
        screenshot_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a screenshot from a content entry

        Delete screenshot from a content

        Required permission: NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            screenshot_id: Unique identifier for the screenshot.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/public/namespaces/{namespace}/users/{userId}/contents/{contentId}/screenshots/{screenshotId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("screenshotId", screenshot_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminContentResource:
    """Admin content endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def generate_file_upload_url(
        self,
        *,
        channel_id: str,
        body: ModelsCreateContentRequestS3 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Uploads UGC content to S3 for a channel

        Uploads UGC content to S3 for the specified channel and creates the content record. The `contentType` field sets the Content-Type header for the S3 presigned upload URL; if omitted, the service uses `fileExtension` instead. The `shareCode`, if provided, must be 7 characters using only `abcdefhkpqrstuxyz`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            channel_id: Unique identifier of the channel to upload content to.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}/contents/s3"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def update_file(
        self,
        *,
        channel_id: str,
        content_id: str,
        body: ModelsAdminUpdateContentRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates UGC content in S3 for a channel

        Updates UGC content in S3 for the specified channel. To replace the content file, set `updateContentFile` to `true` and upload via the URL in `payloadURL.url`. The `contentType` field sets the Content-Type header for the S3 presigned upload URL; if omitted, the service uses `fileExtension`. The `shareCode`, if provided, must be at most 7 characters using only `abcdefhkpqrstuxyz`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            content_id: Unique identifier of the content to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}/contents/s3/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def search_channel(
        self,
        *,
        channel_id: str,
        creator: str | None = None,
        ishidden: str | None = None,
        isofficial: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        subtype: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Searches contents within a channel

        Searches UGC content within a channel. Supports advanced tag filtering with `&` (AND) and `|` (OR) operators and parentheses for priority; for example, `tags=red&(animal|wild)`. AND takes precedence over OR when parentheses are absent. Operands may be alphanumeric, underscore `_`, or dash `-`; operators are `&`, `|`, `(`, `)`. Tag values must be URL-encoded. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            channel_id: Unique identifier of the channel to search within.
            namespace: Game namespace
            creator: Creator name
            ishidden: Set to true to list only hidden contents, false to list only non-hidden contents
            isofficial: Filter only official contents (boolean)
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: name,download,like,date,updatedTime. default=date
            subtype: Content subtype
            tags: Content tag
            type_: Content type
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}/contents/search"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if creator is not None:
            builder = builder.with_query_param("creator", creator)
        if ishidden is not None:
            builder = builder.with_query_param("ishidden", ishidden)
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
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def delete_v1(
        self,
        *,
        channel_id: str,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry from a channel

        Deletes a content entry from the specified channel, including its associated likes.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            content_id: Unique identifier of the content to delete.
            namespace: Game namespace
        """
        warnings.warn(
            "delete_v1 is deprecated: use delete() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_v1(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists user-generated contents in a namespace

        Lists UGC entries in the namespace. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents"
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

    async def bulk_get_v1(
        self,
        *,
        body: ModelsAdminGetContentBulkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponseV1]]:
        """Retrieves content entries by ID

        Retrieves up to 100 content entries by their IDs in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_get_v1 is deprecated: use bulk_get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponseV1.from_dict(x) for x in d],
        )

    async def search(
        self,
        *,
        creator: str | None = None,
        ishidden: str | None = None,
        isofficial: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        orderby: str | None = None,
        sortby: str | None = None,
        subtype: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Searches contents in a namespace

        Searches UGC content in the namespace. Supports advanced tag filtering with `&` (AND) and `|` (OR) operators and parentheses for priority; for example, `tags=red&(animal|wild)`. AND takes precedence over OR when parentheses are absent. Operands may be alphanumeric, underscore `_`, or dash `-`; operators are `&`, `|`, `(`, `)`. Tag values must be URL-encoded. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
            creator: Creator name
            ishidden: Set to true to list only hidden contents, false to list only non-hidden contents
            isofficial: Filter only official contents  (boolean)
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            orderby: Sorting order: asc, desc. default=desc
            sortby: Sorting criteria: name,download,like,date,updatedTime. default=date
            subtype: Content subtype
            tags: Content tag
            type_: Content type
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/search"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if creator is not None:
            builder = builder.with_query_param("creator", creator)
        if ishidden is not None:
            builder = builder.with_query_param("ishidden", ishidden)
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
        if user_id is not None:
            builder = builder.with_query_param("userId", user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def bulk_get_by_share_code_v1(
        self,
        *,
        body: ModelsGetContentBulkByShareCodesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponseV1]]:
        """Retrieves content entries by share code

        Retrieves up to 100 content entries by their sharecodes in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "bulk_get_by_share_code_v1 is deprecated: use bulk_get_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/sharecodes/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponseV1.from_dict(x) for x in d],
        )

    async def get_by_share_code_v1(
        self,
        *,
        share_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Retrieves a content entry by its sharecode

        Retrieves a UGC content entry using its sharecode.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
            share_code: Content sharecode
        """
        warnings.warn(
            "get_by_share_code_v1 is deprecated: use get_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def get_v1(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Retrieves a content entry by ID

        Retrieves a UGC content entry by its ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            content_id: Unique identifier of the content to retrieve.
            namespace: Game namespace
        """
        warnings.warn(
            "get_v1 is deprecated: use get() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def get_preview(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsGetContentPreviewResponse]:
        """Retrieves the preview for a content entry

        Retrieves the preview for a UGC content entry. Preview is a legacy feature; use Screenshots for a better content preview experience.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/preview"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGetContentPreviewResponse.from_dict)

    async def rollback_v1(
        self,
        *,
        content_id: str,
        version_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Restores a content entry to a previous file version

        Rolls back a content entry's file to the specified previous version.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier of the content to roll back.
            namespace: Game namespace
            version_id: Unique identifier of the version to restore.
        """
        warnings.warn(
            "rollback_v1 is deprecated: use rollback() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/rollback/{versionId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("versionId", version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def update_screenshots_v1(
        self,
        *,
        content_id: str,
        body: ModelsUpdateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateScreenshotResponse]:
        """Updates screenshots for a content entry

        Updates screenshots for the specified content. Screenshot descriptions must not exceed 1024 characters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        warnings.warn(
            "update_screenshots_v1 is deprecated: use update_screenshots() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateScreenshotResponse.from_dict)

    async def generate_screenshot_upload_url_v1(
        self,
        *,
        content_id: str,
        body: ModelsCreateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateScreenshotResponse]:
        """Uploads screenshots for a content entry

        Uploads screenshots for the specified content. Provide all fields except `contentType`, which sets the Content-Type header for the presigned upload URL; if omitted, the service uses `fileExtension`. Supported file extensions: `pjp`, `jpg`, `jpeg`, `jfif`, `bmp`, `png`. Screenshot descriptions must not exceed 1024 characters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            content_id: Unique identifier of the content to add screenshots to.
            namespace: Game namespace
        """
        warnings.warn(
            "generate_screenshot_upload_url_v1 is deprecated: use generate_screenshot_upload_url() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateScreenshotResponse.from_dict)

    async def delete_screenshot_v1(
        self,
        *,
        content_id: str,
        screenshot_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a screenshot from a content entry

        Delete existing screenshot from a content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
            screenshot_id: Unique identifier of the screenshot to delete.
        """
        warnings.warn(
            "delete_screenshot_v1 is deprecated: use delete_screenshot() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/screenshots/{screenshotId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("screenshotId", screenshot_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_versions_v1(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsListContentVersionsResponse]:
        """Lists file versions for a content entry

        Lists file versions for the specified content. The service creates a version on content creation and on each update where `updateContentFile` is `true`. Returns only the 10 most recent versions.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
        """
        warnings.warn(
            "list_versions_v1 is deprecated: use list_versions() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/contents/{contentId}/versions"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListContentVersionsResponse.from_dict)

    async def update_file_by_share_code(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        body: ModelsAdminUpdateContentRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates UGC content in S3 by sharecode

        Updates UGC content in S3 identified by its share code. To replace the content file, set `updateContentFile` to `true` and upload via the URL in `payloadURL.url`. The `contentType` field sets the Content-Type header for the S3 presigned upload URL; if omitted, the service uses `fileExtension`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            namespace: Game namespace
            share_code: Sharecode identifying the content to update.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def update_file_user(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsAdminUpdateContentRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates UGC content in S3 for a user's channel

        Updates UGC content in S3 for the specified user's channel. To replace the content file, set `updateContentFile` to `true` and upload via the URL in `payloadURL.url`. The `contentType` field sets the Content-Type header for the S3 presigned upload URL; if omitted, the service uses `fileExtension`. The `shareCode`, if provided, must be at most 7 characters using only `abcdefhkpqrstuxyz`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            content_id: Unique identifier of the content to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def delete_by_share_code_v1(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry by sharecode

        Deletes a content entry identified by its sharecode, including its associated likes.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            namespace: Game namespace
            share_code: Sharecode of the content to delete.
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_by_share_code_v1 is deprecated: use delete_by_share_code() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_user_v1(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a content entry by ID

        Deletes a content entry by its ID, including its associated likes.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier of the channel containing the content.
            content_id: Unique identifier of the content to delete.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "delete_user_v1 is deprecated: use delete_user() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_user_v1(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponseV1]:
        """Lists user-generated contents for a specific user

        Lists UGC entries for the specified user. Use `limit` and `offset` to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        warnings.warn(
            "list_user_v1 is deprecated: use list_user() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/contents"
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
        return parse(response.ok, ModelsPaginatedContentDownloadResponseV1.from_dict)

    async def update_visibility_v1(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsHideContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponseV1]:
        """Updates the hidden status of a user's content

        Updates the hidden status of the specified content, toggling its visibility in listings.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier of the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_visibility_v1 is deprecated: use update_visibility() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v1/admin/namespaces/{namespace}/users/{userId}/contents/{contentId}/hide"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponseV1.from_dict)

    async def list_channel(
        self,
        *,
        channel_id: str,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists official content in a channel

        Lists official content entries in a channel. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            limit: Number of results to return
            name: Content name
            offset: Number of results to skip for pagination
            sort_by: Available values: 				- *createdTime* 				- *createdTime:desc* 				- *createdTime:asc* 				- *updatedTime* 				- *updatedTime:desc* 				- *updatedTime:asc*
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def create(
        self,
        *,
        channel_id: str,
        body: ModelsAdminContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Creates official content in a channel

        Create official content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)

    async def delete(
        self,
        *,
        channel_id: str,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an official content entry

        Delete existing official content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        channel_id: str,
        content_id: str,
        body: ModelsAdminUpdateContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates an official content entry

        Update existing official content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def copy(
        self,
        *,
        channel_id: str,
        content_id: str,
        body: ModelsCopyContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponse]:
        """Copies a content entry to another channel

        Copy existing content from source channel to target channel.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [CREATE]

        Args:
            channel_id: Source channel id
            content_id: Source content id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}/copy"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponse.from_dict)

    async def update_file_location(
        self,
        *,
        channel_id: str,
        content_id: str,
        body: ModelsUpdateFileLocationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates the file location for an official content entry

        Commits the file location for an official content entry after uploading via the generated upload URL.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}/fileLocation"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        channel_id: str,
        content_id: str,
        body: ModelsGenerateContentUploadURLRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGenerateContentUploadURLResponse]:
        """Generates an upload URL for an official content entry

        Generate official content upload URL

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/channels/{channelId}/contents/{contentId}/uploadUrl"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGenerateContentUploadURLResponse.from_dict)

    async def list(
        self,
        *,
        is_official: bool | None = None,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        sub_type: str | None = None,
        tags: list[str] | None = None,
        type_: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists official content in the namespace

        Lists all official content across the namespace. Supports offset-based pagination using offset and limit. For advanced tag filtering, use & for AND, | for OR, and ( ) for grouping. Operator precedence: AND > OR. Allowed operand characters: alphanumeric, underscore, and dash. Tag values must be URL-encoded.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            is_official: Filter by is official
            limit: Number of results to return
            name: Filter by content name
            offset: Number of results to skip for pagination
            sort_by: Sort order of query result available value:  - *createdTime* - *createdTime:desc* - *createdTime:asc* - *download* - *download:desc*  - *download:asc* - *name*  - *name:desc*  - *name:asc* - *updatedTime* - *updatedTime:desc*  - *updatedTime:asc*
            sub_type: Filter by content subType
            tags: Content tag
            type_: Filter by content type
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if is_official is not None:
            builder = builder.with_query_param("isOfficial", is_official)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sub_type is not None:
            builder = builder.with_query_param("subType", sub_type)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if type_ is not None:
            builder = builder.with_query_param("type", type_)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelsAdminGetContentBulkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponse]]:
        """Retrieves content entries by ID

        Retrieves up to 100 content entries per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponse.from_dict(x) for x in d],
        )

    async def bulk_get_by_share_code(
        self,
        *,
        body: ModelsGetContentBulkByShareCodesRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[list[ModelsContentDownloadResponse]]:
        """Retrieves content entries by share code

        Retrieves up to 100 content entries per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/sharecodes/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelsContentDownloadResponse.from_dict(x) for x in d],
        )

    async def get_by_share_code(
        self,
        *,
        share_code: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponse]:
        """Retrieves content by sharecode

        Get content by share code

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            namespace: Game namespace
            share_code: Content sharecode
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponse.from_dict)

    async def get(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponse]:
        """Retrieves a content entry by ID

        Get content by content ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:*:CONTENT [READ]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponse.from_dict)

    async def rollback(
        self,
        *,
        content_id: str,
        version_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsContentDownloadResponseV1]:
        """Restores a content entry to a specific file version

        Restores a content entry to a specified file version.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            version_id: Unique identifier for the file version to restore.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}/rollback/{versionId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("versionId", version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsContentDownloadResponseV1.from_dict)

    async def update_screenshots(
        self,
        *,
        content_id: str,
        body: ModelsUpdateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateScreenshotResponse]:
        """Updates screenshots for an official content entry

        Updates screenshots for an official content entry. Screenshot descriptions must not exceed 1024 characters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateScreenshotResponse.from_dict)

    async def generate_screenshot_upload_url(
        self,
        *,
        content_id: str,
        body: ModelsCreateScreenshotRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateScreenshotResponse]:
        """Uploads screenshots for an official content entry

        Uploads screenshots for an official content entry. The `contentType` field sets the Content-Type header for upload; if omitted, the service uses `fileExtension`. Supported file extensions: `pjp`, `jpg`, `jpeg`, `jfif`, `bmp`, `png`. Screenshot descriptions must not exceed 1024 characters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [CREATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}/screenshots"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateScreenshotResponse.from_dict)

    async def delete_screenshot(
        self,
        *,
        content_id: str,
        screenshot_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a screenshot from a content entry

        Delete screenshot from a content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            screenshot_id: Unique identifier for the screenshot.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}/screenshots/{screenshotId}"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("screenshotId", screenshot_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_versions(
        self,
        *,
        content_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsListContentVersionsResponse]:
        """Lists file versions for a content entry

        Lists file versions for a content entry. The service creates a version each time a user uploads content with `updateContentFile` set to `true`. Returns up to the 10 most recent versions.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/contents/{contentId}/versions"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListContentVersionsResponse.from_dict)

    async def update_by_share_code(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        body: ModelsAdminUpdateContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Updates official content in S3 by sharecode

        *shareCode* format should follows:

        'Max length: 7
        'Available characters: abcdefhkpqrstuxyz

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to update.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/s3/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)

    async def delete_by_share_code(
        self,
        *,
        channel_id: str,
        share_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an official content entry by sharecode

        Delete content by share code

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            namespace: Game namespace
            share_code: Share code identifying the content to delete.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/sharecodes/{shareCode}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("shareCode", share_code)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_user(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user content entry

        Delete user content by content ID

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [DELETE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_user(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsAdminUpdateContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates a user content entry

        Update existing user content

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def update_file_location_user(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsUpdateFileLocationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsUpdateContentResponse]:
        """Updates the file location for a user content entry

        Commits the file location for a user content entry after uploading via the generated upload URL.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/fileLocation"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUpdateContentResponse.from_dict)

    async def generate_user_upload_url(
        self,
        *,
        channel_id: str,
        content_id: str,
        user_id: str,
        body: ModelsGenerateContentUploadURLRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsGenerateContentUploadURLResponse]:
        """Generates an upload URL for a user content entry

        Generate user content upload URL

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            channel_id: Unique identifier for the channel.
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/channels/{channelId}/contents/{contentId}/uploadUrl"
            )
            .with_bearer_token()
            .with_path_param("channelId", channel_id)
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsGenerateContentUploadURLResponse.from_dict)

    async def list_user(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsPaginatedContentDownloadResponse]:
        """Lists content created by a user

        Lists content entries created by a user. Supports offset-based pagination using the offset and limit parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
            sort_by: Available values: 				- *createdTime* 				- *createdTime:desc* 				- *createdTime:asc*
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/contents"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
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
        return parse(response.ok, ModelsPaginatedContentDownloadResponse.from_dict)

    async def update_visibility(
        self,
        *,
        content_id: str,
        user_id: str,
        body: ModelsHideContentRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsCreateContentResponse]:
        """Sets the visibility of a user content entry

        Hide/Unhide user's generated contents

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CONTENT [UPDATE]

        Args:
            content_id: Unique identifier for the content.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/ugc/v2/admin/namespaces/{namespace}/users/{userId}/contents/{contentId}/hide"
            )
            .with_bearer_token()
            .with_path_param("contentId", content_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsCreateContentResponse.from_dict)
