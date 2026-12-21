# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsDataRetrievalResponse,
    ModelsListPersonalDataResponse,
    ModelsUserDataURL,
    ModelsUserPersonalDataResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserAccessRequestsResource:
    """Public user-access-requests endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserPersonalDataResponse]:
        """Retrieves personal data requests for the specified user

        Lists personal data requests for the specified user. Supports offset-based pagination using the `limit` and `offset` parameters.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/requests"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserPersonalDataResponse.from_dict)

    async def submit(
        self,
        *,
        user_id: str,
        password: str,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsDataRetrievalResponse]:
        """Submits a personal data retrieval request for the specified user

        Submit personal data retrieval request.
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
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/requests"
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
        return parse(response.ok, ModelsDataRetrievalResponse.from_dict)

    async def cancel(
        self,
        *,
        request_date: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a user's pending personal data request

        Cancel user's personal data requests
        Requires valid user access token
        Scope: account

        Args:
            namespace: Game namespace
            request_date: Request date in RFC3339 format
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/requests/{requestDate}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestDate", request_date)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_download_url(
        self,
        *,
        request_date: str,
        user_id: str,
        password: str,
        namespace: str | None = None,
    ) -> Result[ModelsUserDataURL]:
        """Generates a personal data download URL for the specified request

        Generates a download URL for the requested personal data. The caller must be authenticated with a valid user access token.

        ### Request Header:
        - **Content-Type: application/x-www-form-urlencoded**

        Args:
            namespace: Game namespace
            request_date: Request date in RFC3339 format
            user_id: AccelByte user ID
            password: IAM password of the user
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/public/namespaces/{namespace}/users/{userId}/requests/{requestDate}/generate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestDate", request_date)
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {
            "password": password,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserDataURL.from_dict)

    async def submit_headless_my(
        self,
        *,
        email: str | None = None,
        language_tag: str | None = None,
    ) -> Result[ModelsDataRetrievalResponse]:
        """Submit my headless personal data request

        Submit a Personal Data Request for headless account scenario (without a password).
        **Typically used by web portal** to invoke headless player GDPR using 3rd platform web authentication.
        Requires a valid access token and a fresh **gdpr_token** cookie (max-age 5 minutes).
        The gdpr_token is issued by the IAM service during 3rd platform web authentication.

        If a full account is available, use &lt;code&gt;POST /gdpr/public/namespaces/{namespace}/users/{userId}/requests&lt;/code&gt; instead.

        ### Request Header:
        - **Content-Type: application/x-www-form-urlencoded**

        Args:
            email: Email address to receive notifications and download links when the generated data is ready.
            language_tag: Language tag for the notification email
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/gdpr/public/users/me/headless/requests"
            )
            .with_bearer_token()
        )
        form: dict[str, Any] = {}
        if email is not None:
            form["email"] = email
        if language_tag is not None:
            form["languageTag"] = language_tag
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDataRetrievalResponse.from_dict)

    async def generate_headless_download_url_my(
        self,
        *,
        request_date: str,
    ) -> Result[ModelsUserDataURL]:
        """Generate my headless personal data download url

        Generate a download url for a completed Personal Data Request for headless account scenario (without a password).
        **Typically used by web portal** to invoke headless player GDPR using 3rd platform web authentication.
        Requires a valid access token and a fresh **gdpr_token** cookie (max-age 5 minutes).
        The gdpr_token is issued by the IAM service during 3rd platform web authentication.

        If a full account is available, use &lt;code&gt;POST /gdpr/public/namespaces/{namespace}/users/{userId}/requests/{requestDate}/generate&lt;/code&gt; instead.

        Args:
            request_date: Request date in RFC3339 format
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/public/users/me/headless/requests/{requestDate}/generate"
            )
            .with_bearer_token()
            .with_path_param("requestDate", request_date)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserDataURL.from_dict)

    async def list_my(self) -> Result[ModelsUserPersonalDataResponse]:
        """Get my personal data requests

        List my personal data requests. Requires a valid access token.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/gdpr/public/users/me/requests")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserPersonalDataResponse.from_dict)

    async def submit_my(
        self,
        *,
        platform_id: str,
        platform_token: str,
        email: str | None = None,
        language_tag: str | None = None,
    ) -> Result[ModelsDataRetrievalResponse]:
        """Submit my personal data request

        Submit a Personal Data Request authenticated by a platform token.
        Requires a valid access token.

        This endpoint is intended for **in-game use** only and requires a valid platformId and platform token.
        If a full account is available, use &lt;code&gt;POST /gdpr/public/namespaces/{namespace}/users/{userId}/requests&lt;/code&gt; instead.

        ### Request Header:
        - **Content-Type: application/x-www-form-urlencoded**

        Args:
            email: Email address to receive notifications and download links when the generated data is ready.
            language_tag: Language tag for the notification email
            platform_id: Platform ID
            platform_token: Platform token
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/gdpr/public/users/me/requests")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "platformId": platform_id,
            "platformToken": platform_token,
        }
        if email is not None:
            form["email"] = email
        if language_tag is not None:
            form["languageTag"] = language_tag
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDataRetrievalResponse.from_dict)

    async def cancel_my(
        self,
        *,
        request_date: str,
    ) -> Result[None]:
        """Cancel my personal data request

        Cancel a pending Personal Data Request by its request date. Requires a valid access token.

        Args:
            request_date: Request date (RFC3339 format)
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/public/users/me/requests/{requestDate}"
            )
            .with_bearer_token()
            .with_path_param("requestDate", request_date)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminUserAccessRequestsResource:
    """Admin user-access-requests endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_all(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsListPersonalDataResponse]:
        """Lists personal data requests across the namespace

        Lists personal data requests across all users in the namespace for the specified date. Supports offset-based pagination using the `limit` and `offset` parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            request_date: Request date with format YYYY-MM-DD. Default value today UTC
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/requests"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if request_date is not None:
            builder = builder.with_query_param("requestDate", request_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsListPersonalDataResponse.from_dict)

    async def list(
        self,
        *,
        user_id: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserPersonalDataResponse]:
        """Retrieves personal data requests for a specific user

        Lists personal data requests for the specified user. Supports offset-based pagination using the `limit` and `offset` parameters.

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/requests"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserPersonalDataResponse.from_dict)

    async def submit(
        self,
        *,
        user_id: str,
        password: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsDataRetrievalResponse]:
        """Submits a personal data retrieval request for a user

        Submits a personal data retrieval request for the specified user.

        ### Request Header:
        - **Content-Type: application/x-www-form-urlencoded**

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            password: IAM password of the user, required if admin requests their own data
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/requests"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {}
        if password is not None:
            form["password"] = password
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsDataRetrievalResponse.from_dict)

    async def cancel(
        self,
        *,
        request_date: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a user's pending personal data request

        Cancel user's personal data requests
        Scope: account

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            request_date: Request date in RFC3339 format
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/requests/{requestDate}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestDate", request_date)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_download_url(
        self,
        *,
        request_date: str,
        user_id: str,
        password: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelsUserDataURL]:
        """Generates a personal data download URL for the specified request

        Generates a download URL for the requested personal data. When the requesting admin is the same user as the target, the admin must provide the password parameter.

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            request_date: Request date in RFC3339 format
            user_id: AccelByte user ID
            password: Required when the requesting admin is the same user as the target.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/gdpr/admin/namespaces/{namespace}/users/{userId}/requests/{requestDate}/generate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestDate", request_date)
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {}
        if password is not None:
            form["password"] = password
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsUserDataURL.from_dict)
