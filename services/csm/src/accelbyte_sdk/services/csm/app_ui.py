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
    ApimodelAppUIResponse,
    ApimodelCreateAppUIRequest,
    ApimodelListAppUIResponse,
    ApimodelUploadFileResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAppUiResource:
    """Admin app-ui endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelListAppUIResponse]:
        """Lists all App UI instances in a namespace

        Retrieves a paginated list of App UI instances. Supports filtering by name and pagination using limit/offset.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APPUI [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Filter by app UI name
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/app-ui"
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
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelListAppUIResponse.from_dict)

    async def create(
        self,
        *,
        body: ApimodelCreateAppUIRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppUIResponse]:
        """Creates an App UI instance

        Creates a new App UI configuration. The App UI can be hosted by AccelByte (the default) or externally.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APPUI [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/app-ui"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppUIResponse.from_dict)

    async def delete(
        self,
        *,
        app_ui_name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an App UI instance

        Permanently deletes an App UI instance and schedules cleanup of associated S3 assets.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APPUI [DELETE]

        Args:
            app_ui_name: Name of the App UI instance to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/app-ui/{appUiName}"
            )
            .with_bearer_token()
            .with_path_param("appUiName", app_ui_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upload_assets(
        self,
        *,
        app_ui_name: str,
        file: FilePart,
        version: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelUploadFileResponse]:
        """Uploads App UI assets as a ZIP archive

        Uploads a ZIP archive of App UI static assets (HTML, CSS, JS, and similar). Files are stored in S3 and served with immutable caching.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:APPUI [UPDATE]

        Args:
            app_ui_name: Name of the App UI instance the assets belong to.
            namespace: Game namespace
            version: Version label for the uploaded assets. Defaults to `default` when omitted.
            file: Zip file containing App UI assets
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/app-ui/{appUiName}/files/upload"
            )
            .with_bearer_token()
            .with_path_param("appUiName", app_ui_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if version is not None:
            builder = builder.with_query_param("version", version)
        builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelUploadFileResponse.from_dict)
