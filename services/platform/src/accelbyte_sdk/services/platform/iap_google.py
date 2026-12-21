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
    GoogleIAPConfigInfo,
    GoogleIAPConfigRequest,
    GoogleIAPReceipt,
    GoogleReceiptResolveResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapGoogleResource:
    """Public iap-google endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def grant(
        self,
        *,
        user_id: str,
        body: GoogleIAPReceipt | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[GoogleReceiptResolveResult]:
        """Verifies a Google IAP receipt and fulfills the item

        Verifies a Google Play IAP receipt and fulfills the corresponding item.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/google/receipt"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GoogleReceiptResolveResult.from_dict)


class AdminIapGoogleResource:
    """Admin iap-google endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[GoogleIAPConfigInfo]:
        """Retrieves the Google IAP configuration

        Get google iap config. Other detail info: Returns: google iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/google"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GoogleIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: GoogleIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[GoogleIAPConfigInfo]:
        """Updates the Google IAP configuration

        Update google iap config. Other detail info: Returns: updated google iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/google"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GoogleIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Google IAP configuration

        Delete google iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/google"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upload_certificate(
        self,
        *,
        file: FilePart | None = None,
        namespace: str | None = None,
    ) -> Result[GoogleIAPConfigInfo]:
        """Uploads a Google Play p12 certificate file

        Upload google play p12 file. Other detail info: Returns: updated google iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            file: The p12 certificate file to upload.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/google/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, GoogleIAPConfigInfo.from_dict)
