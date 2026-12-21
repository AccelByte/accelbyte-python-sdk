# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsDeletionData,
    ModelsDeletionStatus,
    ModelsListDeletionDataResponse,
    ModelsRequestDeleteResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserDeletionRequestsResource:
    """Public user-deletion-requests endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def submit(
        self,
        *,
        user_id: str,
        password: str,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsRequestDeleteResponse]:
        """Submits an account deletion request for the specified user

        Submit user's account deletion request.
        Requires valid user access token and password
        Scope: account

        ### Request Header:
        - **Content-Type: application/x-www-form-urlencoded**

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            language_tag: IETF language tag for the notification email, such as `en` or `fr`.
            password: IAM password of the user
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {
            "password": password,
        }
        if language_tag is not None:
            form["languageTag"] = language_tag
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRequestDeleteResponse.from_dict)

    async def cancel_all(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a user's pending account deletion request

        Cancel user's account deletion request
        Requires valid user access token
        Scope: account

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsDeletionStatus]:
        """Retrieves the account deletion status for the specified user

        Retrieve specific user's account deletion status
        Requires valid user access token
        Scope: account

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/deletions/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDeletionStatus.from_dict)

    async def submit_my(
        self,
        *,
        platform_id: str,
        platform_token: str,
    ) -> Result[ModelsRequestDeleteResponse]:
        """Submits an account deletion request for the current user

        Submits an account deletion request for the current user. Requires a valid platform ID and platform token; for accounts not linked to a third-party platform, use the namespace-scoped deletion operation instead.

        Args:
            platform_id: Third-party platform identifier
            platform_token: Platform token of current logged platform
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/gdpr/public/users/me/deletions")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "platformId": platform_id,
            "platformToken": platform_token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRequestDeleteResponse.from_dict)

    async def cancel_all_my(self) -> Result[None]:
        """Cancels the current user's pending account deletion request

        Cancel my account deletion request
        Requires valid user access token
        """
        builder = (
            self._sdk.raw()
            .delete(self._sdk.config.base_url() + "/gdpr/public/users/me/deletions")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my(self) -> Result[ModelsDeletionStatus]:
        """Retrieves the current user's account deletion status

        Retrieve my account deletion status
        Requires valid user access token
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/gdpr/public/users/me/deletions/status")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDeletionStatus.from_dict)

    async def submit_headless_my(self) -> Result[ModelsRequestDeleteResponse]:
        """Submit my headless account deletion request

        Submit an Account Deletion Request for headless account scenario (without a password).
        **Typically used by web portal** to invoke headless player GDPR using 3rd platform web authentication.
        Requires a valid access token and a fresh **gdpr_token** cookie (max-age 10 seconds).
        The gdpr_token is issued by the IAM service during 3rd platform web authentication.

        If a full account is available, use &lt;code&gt;POST /gdpr/public/namespaces/{namespace}/users/{userId}/deletions&lt;/code&gt; instead.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/gdpr/public/users/me/headless/deletions"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRequestDeleteResponse.from_dict)


class AdminUserDeletionRequestsResource:
    """Admin user-deletion-requests endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_all(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListDeletionDataResponse]:
        """Retrieves all account deletion requests for a specified date

        Lists account deletion requests across all users in the namespace for the specified date. Supports cursor-based pagination via the `after` and `before` query parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER [READ]

        Args:
            namespace: Game namespace
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
            offset: Number of results to skip for pagination
            request_date: The day in UTC of the deletion request. format : YYYY-MM-DD. Default : today time in UTC.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if request_date is not None:
            builder = builder.with_query_param("requestDate", request_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListDeletionDataResponse.from_dict)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsDeletionData]:
        """Retrieves the account deletion request for a specific user

        Retrieve specific user's account deletion request
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDeletionData.from_dict)

    async def submit(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsRequestDeleteResponse]:
        """Submits an account deletion request for a specific user

        Submit user's account deletion request.
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsRequestDeleteResponse.from_dict)

    async def cancel_all(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a user's pending account deletion request

        Cancel user's account deletion request
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/deletions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
