# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelDeleteAppImagesV5Request,
    ApimodelGetAppImageListV5Response,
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
        app: str,
        cached: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelGetAppImageListV5Response]:
        """Get a list of container images (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:IMAGE [READ]&lt;/code&gt;

        Get a list of container images. Default &#39;cached&#39; parameter is &#39;true&#39;.

        Args:
            app: App Name
            namespace: Game namespace
            cached: Get Cached Images
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/images"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if cached is not None:
            builder = builder.with_query_param("cached", cached)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetAppImageListV5Response.from_dict)

    async def delete(
        self,
        *,
        app: str,
        body: ApimodelDeleteAppImagesV5Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Delete app images (v5)

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:IMAGE [DELETE]&lt;/code&gt;

        Deletes the provided image tags from the app image repository.
        Returns 409 if any requested tag is currently referenced by the
        app&#39;s latest deployment.

        Args:
            app: App Name
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/csm/v5/admin/namespaces/{namespace}/apps/{app}/images"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
