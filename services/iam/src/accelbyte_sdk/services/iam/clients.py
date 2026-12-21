# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonClientPermissions,
    ClientmodelClientCreationV3Request,
    ClientmodelClientsUpdateRequest,
    ClientmodelClientsV3Response,
    ClientmodelClientUpdateV3Request,
    ClientmodelClientV3Response,
    ClientmodelV3ClientUpdateSecretRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminClientsResource:
    """Admin clients endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        client_id: str | None = None,
        client_name: str | None = None,
        client_type: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        skip_login_queue: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ClientmodelClientsV3Response]:
        """Lists OAuth 2.0 clients in a namespace

        Lists OAuth 2.0 clients in a namespace with optional filters. Supports offset-based pagination using the limit and offset parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [READ]

        Args:
            namespace: Game namespace
            client_id: OAuth client ID
            client_name: Client name, support fuzzy query
            client_type: OAuth 2.0 client type to filter by. Valid values: 'Public' for browser or mobile clients, 'Confidential' for server-side clients.
            limit: Number of results to return
            offset: Number of results to skip for pagination
            skip_login_queue: Filters results to clients exempted from the login queue. When not specified, results include both exempted and non-exempted clients.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if client_id is not None:
            builder = builder.with_query_param("clientId", client_id)
        if client_name is not None:
            builder = builder.with_query_param("clientName", client_name)
        if client_type is not None:
            builder = builder.with_query_param("clientType", client_type)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if skip_login_queue is not None:
            builder = builder.with_query_param("skipLoginQueue", skip_login_queue)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelClientsV3Response.from_dict)

    async def bulk_update(
        self,
        *,
        body: ClientmodelClientsUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a set of OAuth 2.0 clients

        Updates a set of OAuth 2.0 clients. Specify only the fields to update, e.g. {'ClientName':'E-commerce', 'BaseUri':'https://example.net'}

        **Note for Multi Tenant Mode (Confidential Client):**
        Only Super admin can set permission with resource & action.
        Studio admin & game admin need set permission with permission module.

        **Fields Description:**
        - **clientName** : The client name. Must not be empty if included. e.g E-commerce
        - **namespace** : The namespace where the client lives. e.g sample-game
        - **redirectUri** : Contains the redirect URI used in OAuth callback. Must not be empty if included. e.g https://example.net/platform
        - **audiences** : List of target client IDs intended to receive the token. e.g ['eaaa65618fe24293b00a61454182b435', '40073ee9bc3446d3a051a71b48509a5d']
        - **baseUri** : A base URI of the application, used to verify the token targets the correct resource server. Required for server-type applications. e.g https://example.net/platform
        - **clientPermissions** : Contains the client permissions.
        - **`deletable`** : Whether the client can be deleted (optional). e.g. true
        - **clientPlatform** : Available client platform (optional). Default value: ''.
        - Playstation
        - Xbox
        - Steam
        - Epic
        - IOS
        - GooglePlay
        - Nintendo
        - Oculus
        - **twoFactorEnabled**: Whether 2FA validation is enabled for this client. Default value: false.
        - **oauthAccessTokenExpiration**: Configurable expiration time for access_token. Default value: 0 (uses environment variable).
        - **oauthRefreshTokenExpiration**: Configurable expiration time for refresh_token. Default value: 0 (uses environment variable).
        - **oauthAccessTokenExpirationTimeUnit**: Configurable expiration time unit for access_token; uses previous value if not specified.
        - **oauthRefreshTokenExpirationTimeUnit**: Configurable expiration time unit for refresh_token; uses previous value if not specified.
        - **skipLoginQueue**: Whether this client is exempted from the login queue.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def create(
        self,
        *,
        body: ClientmodelClientCreationV3Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ClientmodelClientV3Response]:
        """Creates a new OAuth 2.0 client

        Creates a new OAuth 2.0 client. New clients automatically receive these scopes: commerce, account, analytics, publishing, social.

        **Note for Multi Tenant Mode (Confidential Client):**
        Only Super admin can set permission with resource & action.
        Studio admin & game admin need set permission with permission module.

        **Fields Description:**
        - **`clientId`** : The client ID. e.g f815e5c44f364993961be3b3f26a7bf4
        - **clientName** : The client name. e.g E-commerce
        - **secret** : The client secret. Empty for public clients; required for confidential clients.
        - **namespace** : The namespace where the client lives. e.g sample-game
        - **redirectUri** : Contains the redirect URI used in OAuth callback. e.g https://example.net/platform
        - **oauthClientType** : The OAuth 2.0 client type. Determines whether authorization requires Proof of Key Exchange (PKCE).
        A public client type does not have a client secret and should use PKCE flow.
        A confidential client type has a client secret and does not use PKCE flow.
        Supported oAuthClientType :
        - **Public**
        - **Confidential**
        - **audiences** : List of target client IDs intended to receive the token. e.g ['eaaa65618fe24293b00a61454182b435', '40073ee9bc3446d3a051a71b48509a5d']
        - **baseUri** : A base URI of the application, used to verify the token targets this client. e.g https://example.net/platform
        - **clientPermissions** : Contains the client permissions.
        - **deletable** : Whether the client is deletable (optional). Default value: true.
        - **clientPlatform**: Available client platform (optional). Default value: ''.
        - Playstation
        - Xbox
        - Steam
        - Epic
        - IOS
        - GooglePlay
        - Nintendo
        - Oculus
        - **twoFactorEnabled**: Whether 2FA validation is enabled for this client. Default value: false.
        - **oauthAccessTokenExpiration**: Configurable expiration time for access_token. Default value: 0 (uses environment variable).
        - **oauthRefreshTokenExpiration**: Configurable expiration time for refresh_token. Default value: 0 (uses environment variable).
        - **oauthAccessTokenExpirationTimeUnit**: Configurable expiration time unit for access_token. Default value: SECONDS.
        - **oauthRefreshTokenExpirationTimeUnit**: Configurable expiration time unit for refresh_token. Default value: SECONDS.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelClientV3Response.from_dict)

    async def get(
        self,
        *,
        client_id: str,
        namespace: str | None = None,
    ) -> Result[ClientmodelClientV3Response]:
        """Retrieves an OAuth 2.0 client by ID

        Returns the configuration details for a specific OAuth 2.0 client.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [READ]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelClientV3Response.from_dict)

    async def delete(
        self,
        *,
        client_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes an OAuth 2.0 client

        Deletes a specific OAuth 2.0 client from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [DELETE]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        client_id: str,
        body: ClientmodelClientUpdateV3Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ClientmodelClientV3Response]:
        """Updates an OAuth 2.0 client

        Updates an OAuth 2.0 client. Specify only the fields to update, e.g. {'ClientName':'E-commerce', 'BaseUri':'https://example.net'}

        **Note for Multi Tenant Mode (Confidential Client):**
        Only Super admin can set permission with resource & action.
        Studio admin & game admin need set permission with permission module.

        **Fields Description:**
        - **clientName** : The client name. Must not be empty if included. e.g E-commerce
        - **namespace** : The namespace where the client lives. e.g sample-game
        - **redirectUri** : Contains the redirect URI used in OAuth callback. Must not be empty if included. e.g https://example.net/platform
        - **audiences** : List of target client IDs intended to receive the token. e.g ['eaaa65618fe24293b00a61454182b435', '40073ee9bc3446d3a051a71b48509a5d']
        - **baseUri** : A base URI of the application, used to verify the token targets the correct resource server. Required for server-type applications. e.g https://example.net/platform
        - **clientPermissions** : Contains the client permissions.
        - **`deletable`** : Whether the client can be deleted (optional). e.g. true
        - **clientPlatform** : Available client platform (optional). Default value: ''.
        - Playstation
        - Xbox
        - Steam
        - Epic
        - IOS
        - GooglePlay
        - Nintendo
        - Oculus
        - **twoFactorEnabled**: Whether 2FA validation is enabled for this client. Default value: false.
        - **oauthAccessTokenExpiration**: Configurable expiration time for access_token. Default value: 0 (uses environment variable).
        - **oauthRefreshTokenExpiration**: Configurable expiration time for refresh_token. Default value: 0 (uses environment variable).
        - **oauthAccessTokenExpirationTimeUnit**: Configurable expiration time unit for access_token; uses previous value if not specified.
        - **oauthRefreshTokenExpirationTimeUnit**: Configurable expiration time unit for refresh_token; uses previous value if not specified.
        - **skipLoginQueue**: Whether this client is exempted from the login queue.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ClientmodelClientV3Response.from_dict)

    async def update_permissions(
        self,
        *,
        client_id: str,
        body: AccountcommonClientPermissions | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Replaces all permissions for an OAuth 2.0 client

        **Note for Multi Tenant Mode:**
        This is for super admin only.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def add_permissions(
        self,
        *,
        client_id: str,
        body: AccountcommonClientPermissions | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Adds permissions to an OAuth 2.0 client

        **Note for Multi Tenant Mode:**
        This is for super admin only.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_permission(
        self,
        *,
        action: int,
        client_id: str,
        resource: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a specific permission from an OAuth 2.0 client

        **Note for Multi Tenant Mode:**
        This is for super admin only.

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            action: Action, value must be in range 1-15
            client_id: OAuth client ID
            namespace: Game namespace
            resource: Resource Name
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/clients/{clientId}/permissions/{resource}/{action}"
            )
            .with_bearer_token()
            .with_path_param("action", action)
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resource", resource)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_secret(
        self,
        *,
        client_id: str,
        body: ClientmodelV3ClientUpdateSecretRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the secret for an OAuth client

        Update Client Secret

        Required permission: ADMIN:NAMESPACE:{namespace}:CLIENT [UPDATE]

        Args:
            client_id: OAuth client ID
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/{clientId}/secret"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
