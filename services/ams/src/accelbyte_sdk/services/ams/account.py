# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    APIAccountCreateRequest,
    APIAccountCreateResponse,
    APIAccountLinkRequest,
    APIAccountLinkResponse,
    APIAccountLinkTokenResponse,
    APIAccountResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AccountResource:
    """Public account endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIAccountResponse]:
        """Retrieves the account associated with the namespace

        Retrieves the AMS account associated with the namespace.

        Required permission: NAMESPACE:{namespace}:AMS:ACCOUNT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/ams/v1/namespaces/{namespace}/account")
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAccountResponse.from_dict)


class AdminAccountResource:
    """Admin account endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIAccountResponse]:
        """Retrieves the account associated with the namespace

        Retrieves the AMS account associated with the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:ACCOUNT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/account"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAccountResponse.from_dict)

    async def create(
        self,
        *,
        body: APIAccountCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIAccountCreateResponse]:
        """Creates a new AMS account

        Creates an AMS account for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:ACCOUNT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/account"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAccountCreateResponse.from_dict)

    async def get_link_token(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[APIAccountLinkTokenResponse]:
        """Retrieves an account link token

        Returns a link token that lets you connect another namespace to the account associated with the provided namespace. This operation fails if the specified namespace is not linked to an account.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:ACCOUNT [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/account/link"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAccountLinkTokenResponse.from_dict)

    async def link(
        self,
        *,
        body: APIAccountLinkRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[APIAccountLinkResponse]:
        """Links an account to a namespace

        Links an existing AMS account to the namespace by using a valid account link token. The request fails if the namespace is already linked to an account.

        Required permission: ADMIN:NAMESPACE:{namespace}:ARMADA:ACCOUNT [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/ams/v1/admin/namespaces/{namespace}/account/link"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, APIAccountLinkResponse.from_dict)
