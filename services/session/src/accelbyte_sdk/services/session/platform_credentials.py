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
    ApimodelsPutPlatformCredentialsRequest,
    ApimodelsXblCertificateResponseBody,
    ModelsPlatformCredentials,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminPlatformCredentialsResource:
    """Admin platform-credentials endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsPlatformCredentials]:
        """Retrieves platform credentials for native session sync

        Platform credentials for native session synchronization.
        PSN:
        - clientID: Auth Server (Client Credential) ClientID
        - clientSecret: Auth Server (Client Credential) Secret. For security, only the first few characters are visible.
        - scope: should be psn:s2s.service (For Sync non PSN member to PSN Session)

        XBOX:
        - namespace: namespace of the configuration
        - businessPartnerCertFileName: name of pfx xbox configuration file
        - businessPartnerCertFileBytes: the pfx configuration file
        - updatedAt: date time of the last record update
        - createdAt: creation date and time of the record
        - createdBy: the actor who trigger the xbox configuration sync

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlatformCredentials.from_dict)

    async def update(
        self,
        *,
        body: ApimodelsPutPlatformCredentialsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlatformCredentials]:
        """Updates platform credentials for native session sync

        Update platform credentials for Native Session sync. Currently supports PSN platform.
        Send an empty body to clear data.
        PSN:
        - clientID: Auth Server (Client Credential) ClientID
        - clientSecret: Auth Server (Client Credential) Secret
        - scope: psn:s2s.service (For Sync non PSN member to PSN Session)

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlatformCredentials.from_dict)

    async def delete_all(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes all platform credentials for the namespace

        Delete platform credentials used for Native Session sync.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes platform credentials for the specified platform

        Delete platform credentials for specific platform used for Native Session sync. Supported platforms: XBOX, PSN

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [DELETE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials/{platformId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def sync(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsXblCertificateResponseBody]:
        """Syncs platform credentials from the platform service

        Sync Platform Credentials.

        Supported Platforms:
        1. XBOX
        With this method, the service syncs with the platform to retrieve the existing PFX certificate uploaded through the IAP service.
        If the API returns Not Found, either:
        a. upload PFX file to IAP. You can access it from Admin Portal Admin Portal.
        b. upload PFX file through Session API the Xbox certificate upload operation
        We recommend approach #a, since you need to only upload the file once, and the service will do the sync.
        If you set the PFX through Session service, when you call this operation, the service syncs and replaces the existing PFX file with the one from Platform (IAP).

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials/{platformId}/sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsXblCertificateResponseBody.from_dict)

    async def upload(
        self,
        *,
        platform_id: str,
        file: FilePart,
        password: str,
        description: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Uploads certificates for the Xbox platform

        Upload certificates for XBox. Certificate must be in the valid form of PFX format.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PLATFORMCREDENTIAL [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            description: The description of the uploaded file
            file: The file to upload
            password: The uploaded file password
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/platform-credentials/{platformId}/upload"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "password": password,
        }
        if description is not None:
            form["description"] = description
        builder = builder.with_form_data(form)
        builder = builder.with_multipart_file("file", file)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
