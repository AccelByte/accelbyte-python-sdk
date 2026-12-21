# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIImageDetails,
    APIImageList,
    APIImageStorage,
    APIImageUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminImagesResource:
    """Admin images endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        count: int | None = None,
        in_use: str | None = None,
        is_protected: bool | None = None,
        name: str | None = None,
        offset: int | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
        status: str | None = None,
        tag: str | None = None,
        target_architecture: str | None = None,
        namespace: str | None = None,
    ) -> Result[APIImageList]:
        """Retrieves a list of existing images

        Returns images that currently exist in the linked account, including uploaded, uploading, and building images. This operation fails if the namespace is not linked to an account.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [READ]

        Args:
            namespace: Game namespace
            count: The count of image list
            in_use: Whether to return only images that are currently in use.
            is_protected: The image protected
            name: The image name
            offset: Number of results to skip for pagination
            sort_by: Field to sort the returned images by.
            sort_direction: Sort direction for the returned images.
            status: The image status
            tag: The image tag
            target_architecture: Target architecture to filter by. Supported values: `linux-x86_64`, `linux-arm_64`.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if count is not None:
            builder = builder.with_query_param("count", count)
        if in_use is not None:
            builder = builder.with_query_param("inUse", in_use)
        if is_protected is not None:
            builder = builder.with_query_param("isProtected", is_protected)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if sort_by is not None:
            builder = builder.with_query_param("sortBy", sort_by)
        if sort_direction is not None:
            builder = builder.with_query_param("sortDirection", sort_direction)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if tag is not None:
            builder = builder.with_query_param("tag", tag)
        if target_architecture is not None:
            builder = builder.with_query_param(
                "targetArchitecture", target_architecture
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIImageList.from_dict)

    async def get_storage(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIImageStorage]:
        """Retrieves current usage for image storage

        Returns the account's image storage usage, including the free tier quota.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images-storage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIImageStorage.from_dict)

    async def get(
        self,
        *,
        image_id: str,
        namespace: str | None = None,
    ) -> Result[APIImageDetails]:
        """Retrieves image details

        Retrieves the specified image.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [READ]

        Args:
            image_id: Unique identifier for the image to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images/{imageID}"
            )
            .with_bearer_token()
            .with_path_param("imageID", image_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIImageDetails.from_dict)

    async def mark_for_deletion(
        self,
        *,
        image_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Marks the image for deletion

        Marks an image for deletion. The image stops being available to fleets, and the cleanup process deletes it later.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [DELETE]

        Args:
            image_id: Unique identifier for the image to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images/{imageID}"
            )
            .with_bearer_token()
            .with_path_param("imageID", image_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        image_id: str,
        body: APIImageUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIImageDetails]:
        """Updates an image

        Updates the image name, protection setting, and tags for the specified image.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [UPDATE]

        Args:
            image_id: Unique identifier for the image to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images/{imageID}"
            )
            .with_bearer_token()
            .with_path_param("imageID", image_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIImageDetails.from_dict)

    async def unmark_for_deletion(
        self,
        *,
        image_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Returns an image to active use

        Restores an image marked for deletion so fleets can use it again.

        Required permission: ADMIN:NAMESPACE:{namespace}:AMS:IMAGE [DELETE]

        Args:
            image_id: Unique identifier for the image to restore.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/images/{imageID}/restore"
            )
            .with_bearer_token()
            .with_path_param("imageID", image_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
