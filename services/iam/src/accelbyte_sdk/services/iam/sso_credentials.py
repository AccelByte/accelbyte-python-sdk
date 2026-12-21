# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelSSOPlatformCredentialRequest,
    ModelSSOPlatformCredentialResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminSsoCredentialsResource:
    """Admin sso-credentials endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[list[ModelSSOPlatformCredentialResponse]]:
        """Lists all SSO platform credentials

        Returns all active SSO platform credentials. Supports offset-based pagination using the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:*:SSO [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/sso"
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
        return parse(
            response.ok,
            lambda d: [ModelSSOPlatformCredentialResponse.from_dict(x) for x in d],
        )

    async def get(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[ModelSSOPlatformCredentialResponse]:
        """Retrieves SSO platform credentials

        This is the API to Get SSO Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:SSO [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/sso"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelSSOPlatformCredentialResponse.from_dict)

    async def create(
        self,
        *,
        platform_id: str,
        body: ModelSSOPlatformCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelSSOPlatformCredentialResponse]:
        """Adds SSO platform credentials

        Adds SSO platform credentials for the specified namespace and platform.

        ## Supported platforms:
        - **discourse**: The ssoUrl is the discourse forum URL. Example: https://forum.example.com
        - **azure with SAML**: **appId** is the application identifier in the IdP (EntityID in Azure). **acsUrl** is the service provider URL where the identity provider redirects with its authentication response. **federationMetadataUrl** is the IdP metadata URL used to establish a trust relationship.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:SSO [CREATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/sso"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelSSOPlatformCredentialResponse.from_dict)

    async def delete(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes SSO platform credentials

        This is the API to Delete SSO Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:SSO [DELETE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/sso"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        platform_id: str,
        body: ModelSSOPlatformCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelSSOPlatformCredentialResponse]:
        """Updates SSO platform credentials

        This is the API to Delete SSO Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:SSO [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/sso"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelSSOPlatformCredentialResponse.from_dict)
