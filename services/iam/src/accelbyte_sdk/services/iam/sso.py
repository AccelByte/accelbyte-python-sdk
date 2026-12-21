# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class SsoResource:
    """Public sso endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def authenticate_with_saml(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        error: str | None = None,
    ) -> Result[None]:
        """Authenticates a user via a SAML platform

        Authenticates a user via a SAML platform. Deactivated or login-banned users cannot log in.
        ## Supported platforms:
        - **azure**
                Microsoft login page will redirect to this operation after login success
        as defined in the SAML authentication request.

        Args:
            platform_id: Third-party platform identifier
            code: The authorization code from 3rd party OAuth server
            error: The error message from Identity Provider (IdP)
            state: State value containing the authorization request ID, used to match this callback to the original authorization request.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/sso/saml/platforms/{platformId}/authenticate"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        if error is not None:
            builder = builder.with_query_param("error", error)
        builder = builder.with_query_param("state", state)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def login_client(
        self,
        *,
        platform_id: str,
        payload: str | None = None,
    ) -> Result[None]:
        """Starts an SSO login for a platform client.

        Starts the SSO login flow for the specified platform.

        Args:
            platform_id: Third-party platform identifier
            payload: Key-value data received from the SSO client, URL-escaped.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/sso/{platformId}")
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        if payload is not None:
            builder = builder.with_query_param("payload", payload)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def logout_client(
        self,
        *,
        platform_id: str,
    ) -> Result[None]:
        """Logs out from an SSO platform session

        Logout user's session on platform that logged in using SSO.

        Supported platforms:
        - discourse

        Args:
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/sso/{platformId}/logout")
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
