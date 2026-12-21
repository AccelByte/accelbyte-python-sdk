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
    AppleIAPConfigInfo,
    AppleIAPConfigRequest,
    AppleIAPConfigVersionInfo,
    AppleIAPReceipt,
    AppleIAPRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapAppleResource:
    """Public iap-apple endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config_version(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[AppleIAPConfigVersionInfo]:
        """Retrieves the Apple IAP configuration version

        Get apple config version.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/iap/apple/config/version"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppleIAPConfigVersionInfo.from_dict)

    async def grant_v1(
        self,
        *,
        user_id: str,
        body: AppleIAPReceipt | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Verifies an Apple IAP receipt and fulfills the item

        Verifies an Apple IAP receipt and fulfills the corresponding item. Subscription purchases are not supported.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "grant_v1 is deprecated: use grant() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/apple/receipt"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def grant(
        self,
        *,
        user_id: str,
        body: AppleIAPRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Verifies an Apple IAP transaction and fulfills the item

        Verifies an Apple IAP transaction and fulfills the corresponding item, including subscription purchases.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/v2/public/namespaces/{namespace}/users/{userId}/iap/apple/receipt"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminIapAppleResource:
    """Admin iap-apple endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[AppleIAPConfigInfo]:
        """Retrieves the Apple IAP configuration

        Get apple iap config. Other detail info: Returns: apple iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/apple"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppleIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: AppleIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AppleIAPConfigInfo]:
        """Updates the Apple IAP configuration

        Update apple iap config. Other detail info: Returns: updated apple iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/apple"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppleIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Apple IAP configuration

        Delete apple iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/apple"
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
    ) -> Result[AppleIAPConfigInfo]:
        """Uploads an Apple Store p8 certificate file

        Upload Apple Store p8 file. Other detail info: Returns: updated apple iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            file: The p8 certificate file to upload.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/apple/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AppleIAPConfigInfo.from_dict)
