# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelCheckAvailabilityResponse,
    ModelPlatformDefaultsResponse,
    ModelPlatformDomainDeleteRequest,
    ModelPlatformDomainPatchRequest,
    ModelPlatformDomainResponse,
    ModelPlatformDomainUpdateRequest,
    ModelPublicThirdPartyPlatformInfo,
    ModelThirdPartyLoginPlatformCredentialRequest,
    ModelThirdPartyLoginPlatformCredentialResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PlatformCredentialsResource:
    """Public platform-credentials endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_active_oidc(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelPublicThirdPartyPlatformInfo]]:
        """Retrieves active third-party platform credentials for public use

        This is the Public API to Get All Active 3rd Platform Credential.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/platforms/clients/active"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelPublicThirdPartyPlatformInfo.from_dict(x) for x in d],
        )

    async def list_oidc(
        self,
        *,
        client_id: str,
        namespace: str | None = None,
    ) -> Result[list[ModelPublicThirdPartyPlatformInfo]]:
        """Retrieves the active OIDC platform credential for a client

        This is the Public API to Get All Active OIDC Platform Credential By Client ID

        Args:
            namespace: Game namespace
            client_id: OAuth client ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/platforms/clients/oidc"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("clientId", client_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [ModelPublicThirdPartyPlatformInfo.from_dict(x) for x in d],
        )


class AdminPlatformCredentialsResource:
    """Admin platform-credentials endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelThirdPartyLoginPlatformCredentialResponse]]:
        """Lists all third-party platform credentials

        This is the API to Get All Active 3rd Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:*:CLIENT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/all/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                ModelThirdPartyLoginPlatformCredentialResponse.from_dict(x) for x in d
            ],
        )

    async def list_active(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelThirdPartyLoginPlatformCredentialResponse]]:
        """Lists all active third-party platform credentials

        This is the API to Get All Active 3rd Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:*:CLIENT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/all/clients/active"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [
                ModelThirdPartyLoginPlatformCredentialResponse.from_dict(x) for x in d
            ],
        )

    async def get(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[ModelThirdPartyLoginPlatformCredentialResponse]:
        """Retrieves third-party platform credentials

        This is the API to Get 3rd Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:CLIENT [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ModelThirdPartyLoginPlatformCredentialResponse.from_dict
        )

    async def create(
        self,
        *,
        platform_id: str,
        body: ModelThirdPartyLoginPlatformCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelThirdPartyLoginPlatformCredentialResponse]:
        """Adds third-party platform credentials

        Adds a third-party platform credential. Configuration varies by platform:
        - The secret for **apple** is a base64-encoded private key.
        - No secret for **awscognito**; configure AWS Cognito Region and User Pool.
        - The secret for **discord** is the client secret of the twitch client ID.
        - The secret for **epicgames** is the client secret of the epicgames client ID.
        - The secret for **facebook** is the client secret of the facebook client ID.
        - The secret for **google** is the client secret of the google OAuth client.
        - No secret for **nintendo**; configure the app ID of the game.
        - No secret for **netflix**; configure the Root, Public, Private Key certificate PEM file and target environment. Values: [sandbox, production].
        - The secret for **oculus** is the app secret of the oculus app.
        - The secret for **ps4, ps5, and ps4web** is the client secret of the PSN web server.
        - The secret for **steam** is the Steam Web API Key.
        - The secret for **steamopenid** is the Steam Web API Key.
        - The secret for **twitch** is the client secret of the twitch client.
        - The secret for **live** is the Relying Party Private Key in base64-encoded PEM format.
        - The secret for **xblwebapi** is the client secret of the XBL client.

        When generic OAuth flow is enabled:
        - Supported values for TokenAuthenticationType: **code, idToken and bearerToken**
        - `TokenClaimsMapping` extracts user info from idToken claims or user info accessed using bearerToken.
        It is a JSON format where keys must be `name`, `email` and `avatarUrl`,
        since the service looks up these keys when extracting user info. Default claims keys: userIdentity/sub, name, email and avatarUrl/picture.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:CLIENT [CREATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ModelThirdPartyLoginPlatformCredentialResponse.from_dict
        )

    async def delete(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes third-party platform credentials

        This is the API to Delete 3rd Platform Credential.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:CLIENT [DELETE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients"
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
        body: ModelThirdPartyLoginPlatformCredentialRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelThirdPartyLoginPlatformCredentialResponse]:
        """Updates third-party platform credentials

        Updates a third-party platform credential. Configuration varies by platform:
        - The secret for **apple** is a base64-encoded private key.
        - No secret for **awscognito**; configure AWS Cognito Region and User Pool.
        - The secret for **discord** is the client secret of the twitch client ID.
        - The secret for **epicgames** is the client secret of the epicgames client ID.
        - The secret for **facebook** is the client secret of the facebook client ID.
        - The secret for **google** is the client secret of the google OAuth client.
        - No secret for **nintendo**; configure the app ID of the game.
        - No secret for **netflix**; configure the Root, Public, Private Key certificate PEM file and target environment. Values: [sandbox, production].
        - The secret for **oculus** is the app secret of the oculus app.
        - The secret for **ps4, ps5, and ps4web** is the client secret of the PSN web server.
        - The secret for **steam** is the Steam Web API Key.
        - The secret for **steamopenid** is the Steam Web API Key.
        - The secret for **twitch** is the client secret of the twitch client.
        - The secret for **live** is the Relying Party Private Key in base64-encoded PEM format.
        - The secret for **xblwebapi** is the client secret of the XBL client.

        When generic OAuth flow is enabled:
        - Supported values for TokenAuthenticationType: **code, idToken and bearerToken**
        - `TokenClaimsMapping` extracts user info from idToken claims or user info accessed using bearerToken.
        It is a JSON format where keys must be `name`, `email` and `avatarUrl`,
        since the service looks up these keys when extracting user info. Default claims keys: userIdentity/sub, name, email and avatarUrl/picture.

        Required permission: ADMIN:NAMESPACE:{namespace}:PLATFORM:{platformId}:CLIENT [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ModelThirdPartyLoginPlatformCredentialResponse.from_dict
        )

    async def set_domain(
        self,
        *,
        platform_id: str,
        body: ModelPlatformDomainUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelPlatformDomainResponse]:
        """Sets third-party platform domain configuration

        Creates or replaces a third-party platform domain. When updating an existing domain, replaces the entire configuration.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENTDOMAIN [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients/domain"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformDomainResponse.from_dict)

    async def delete_domain(
        self,
        *,
        platform_id: str,
        body: ModelPlatformDomainDeleteRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes a third-party platform domain

        Removes a third-party platform domain. When `ssoGroups` is specified, the service removes only the SSO group from the domain without deleting the domain itself.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENTDOMAIN [DELETE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients/domain"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_domain(
        self,
        *,
        platform_id: str,
        body: ModelPlatformDomainPatchRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelPlatformDomainResponse]:
        """Updates third-party platform domain configuration

        Creates or partially updates a third-party platform domain. When updating an existing domain, applies a partial update.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENTDOMAIN [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/clients/domain"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformDomainResponse.from_dict)

    async def check_availability(
        self,
        *,
        platform_id: str,
    ) -> Result[ModelCheckAvailabilityResponse]:
        """Checks the availability of a third-party platform

        This is the API to check specific 3rd party platform availability.
        Passing platform group name or it's member will return same platform availability data
        Supported third party platform and platform group:
        - PSN group(psn)
        - ps4web
        - ps4
        - ps5

        Required permission: ADMIN:PLATFORM [READ]

        Args:
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/platforms/{platformId}/availability"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCheckAvailabilityResponse.from_dict)

    async def get_defaults(
        self,
        *,
        platform_id: str,
    ) -> Result[ModelPlatformDefaultsResponse]:
        """Get Third Party Platform Defaults

        Returns the built-in default configuration values for a given platform.

        Args:
            platform_id: Platform ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/platforms/{platformId}/defaults"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformDefaultsResponse.from_dict)
