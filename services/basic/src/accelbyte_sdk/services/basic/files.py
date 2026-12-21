# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FileUploadURLInfo,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class FilesResource:
    """Public files endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def generate_upload_url(
        self,
        *,
        folder: str,
        file_type: str,
        namespace: str | None = None,
    ) -> Result[FileUploadURLInfo]:
        """Generates an upload URL

        Generates a pre-signed upload URL for the specified folder. The URL is valid for 10 minutes.

        Required permission: NAMESPACE:{namespace}:FILEUPLOAD [CREATE]

        Args:
            folder: Destination folder for the uploaded file. Must be 1–6 characters; `\\` and `<>` are not allowed.
            namespace: Game namespace
            file_type: One of the these types: jpeg, jpg, png, bmp, gif, mp3, bin, webp
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/folders/{folder}/files"
            )
            .with_bearer_token()
            .with_path_param("folder", folder)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("fileType", file_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FileUploadURLInfo.from_dict)

    async def generate_user_upload_url(
        self,
        *,
        user_id: str,
        file_type: str,
        category: str | None = None,
        namespace: str | None = None,
    ) -> Result[FileUploadURLInfo]:
        """Generates an upload URL for user content

        Generates a pre-signed upload URL for user content. The URL is valid for 10 minutes. Storage limits vary by upload category:

        - **Default**: 10 files and 100 MB per user.
        - **Reporting**: 3 files and 30 MB per user per hour.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:FILEUPLOAD [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            category: Upload category. Supported categories: default, reporting
            file_type: One of the these types: jpeg, jpg, png, bmp, gif, mp3, bin, webp
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/files"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        builder = builder.with_query_param("fileType", file_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FileUploadURLInfo.from_dict)


class AdminFilesResource:
    """Admin files endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def generate_upload_url(
        self,
        *,
        folder: str,
        file_type: str,
        namespace: str | None = None,
    ) -> Result[FileUploadURLInfo]:
        """Generates an upload URL

        Generates a pre-signed upload URL for the specified folder. The URL is valid for 10 minutes.

        Required permission: ADMIN:NAMESPACE:{namespace}:FILEUPLOAD [CREATE]

        Args:
            folder: Destination folder for the uploaded file. Must be 1–6 characters; `\\` and `<>` are not allowed.
            namespace: Game namespace
            file_type: One of the these types: jpeg, jpg, png, bmp, gif, mp3, bin, webp, mp4, webm
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/folders/{folder}/files"
            )
            .with_bearer_token()
            .with_path_param("folder", folder)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("fileType", file_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FileUploadURLInfo.from_dict)

    async def generate_user_upload_url(
        self,
        *,
        user_id: str,
        file_type: str,
        category: str | None = None,
        namespace: str | None = None,
    ) -> Result[FileUploadURLInfo]:
        """Generates an upload URL for user content

        Generates a pre-signed upload URL for user content. The URL is valid for 10 minutes.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:FILEUPLOAD [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            category: Upload category. Supported categories: default, reporting
            file_type: One of the these types: jpeg, jpg, png, bmp, gif, mp3, bin, webp, mp4, webm
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/files"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if category is not None:
            builder = builder.with_query_param("category", category)
        builder = builder.with_query_param("fileType", file_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FileUploadURLInfo.from_dict)
