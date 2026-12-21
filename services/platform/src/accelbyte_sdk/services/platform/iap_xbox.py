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
    XblIAPConfigInfo,
    XblIAPConfigRequest,
    XblReconcileRequest,
    XblReconcileResult,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IapXboxResource:
    """Public iap-xbox endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def sync_inventory(
        self,
        *,
        user_id: str,
        body: XblReconcileRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[XblReconcileResult]]:
        """Syncs Xbox inventory items for a user

        Syncs Xbox inventory items and fulfills any unmapped entitlements.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:IAP [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/public/namespaces/{namespace}/users/{userId}/iap/xbl/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [XblReconcileResult.from_dict(x) for x in d]
        )


class AdminIapXboxResource:
    """Admin iap-xbox endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[XblIAPConfigInfo]:
        """Retrieves the Xbox Live IAP configuration

        Get xbox iap config. Other detail info: Returns: xbox iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/xbl"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, XblIAPConfigInfo.from_dict)

    async def update_config(
        self,
        *,
        body: XblIAPConfigRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[XblIAPConfigInfo]:
        """Updates the Xbox Live IAP configuration

        Update xbl iap config. Other detail info: Returns: updated xbl iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/xbl"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, XblIAPConfigInfo.from_dict)

    async def delete_config(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the Xbox Live IAP configuration

        Delete xbl iap config.

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/xbl"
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
        password: str | None = None,
        namespace: str | None = None,
    ) -> Result[XblIAPConfigInfo]:
        """Uploads an Xbox Live business partner certificate file

        Upload xbl business partner cert file. Other detail info: Returns: updated xbl iap config

        Required permission: ADMIN:NAMESPACE:{namespace}:IAP:CONFIG [UPDATE]

        Args:
            namespace: Game namespace
            file: The business partner certificate file to upload.
            password: Password for the certificate file.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/platform/admin/namespaces/{namespace}/iap/config/xbl/cert"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {}
        if password is not None:
            form["password"] = password
        builder = builder.with_form_data(form)
        if file is not None:
            builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, XblIAPConfigInfo.from_dict)
