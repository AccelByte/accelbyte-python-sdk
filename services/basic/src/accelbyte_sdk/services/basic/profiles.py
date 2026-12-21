# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    UserProfileAdmin,
    UserProfileBulkRequest,
    UserProfileCreate,
    UserProfileInfo,
    UserProfilePrivateCreate,
    UserProfilePrivateInfo,
    UserProfilePublicInfo,
    UserProfileStatusUpdate,
    UserProfileUpdate,
    UserZipCode,
    UserZipCodeUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class ProfilesResource:
    """Public profiles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def bulk_get_public_by_user_ids(
        self,
        *,
        user_ids: str,
        namespace: str | None = None,
    ) -> Result[list[UserProfilePublicInfo]]:
        """Retrieves public user profile info by user IDs

        Retrieves public profile information for the specified user IDs.

        Args:
            namespace: Game namespace
            user_ids: User IDs, should follow UUID version 4 without hyphen, separate the IDs using comma
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/profiles/public"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("userIds", user_ids)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [UserProfilePublicInfo.from_dict(x) for x in d]
        )

    async def bulk_get_public(
        self,
        *,
        body: UserProfileBulkRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserProfilePublicInfo]]:
        """Retrieves public user profile info in bulk by user IDs

        Retrieves public profile information for a list of user IDs.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/profiles/public"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [UserProfilePublicInfo.from_dict(x) for x in d]
        )

    async def get_by_public_id(
        self,
        *,
        public_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfilePublicInfo]:
        """Retrieves public user profile by public ID

        Retrieves the public user profile associated with the given public ID.

        Args:
            namespace: Game namespace
            public_id: User public id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/profiles/public/byPublicId"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("publicId", public_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePublicInfo.from_dict)

    async def get_my(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Retrieves my profile

        Retrieves the profile of the authenticated user in the specified namespace. Use the publisher namespace to get the publisher user profile, or the game namespace to get the game user profile. Language format: `en`, `en-US`. Timezone: IANA format, e.g. `Asia/Shanghai`.

        Required permission: NAMESPACE:{namespace}:PROFILE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def update_my(
        self,
        *,
        body: UserProfileUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Updates my profile

        Updates the authenticated user's profile in the target namespace. If the token's namespace differs from the target namespace, AccelByte automatically maps the user ID. Language format: `en`, `en-US`. Timezone: IANA format, e.g. `Asia/Shanghai`.

        Required permission: NAMESPACE:{namespace}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def create_my(
        self,
        *,
        body: UserProfilePrivateCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Creates my profile

        Creates the authenticated user's profile in the specified namespace. Use the publisher namespace to create a publisher user profile, or the game namespace for a game user profile. Language format: `en`, `en-US`. Timezone: IANA format, e.g. `Asia/Shanghai`.

        Required permission: NAMESPACE:{namespace}:PROFILE [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def get_my_private_custom_attributes(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves my private custom attributes

        Retrieves the private custom attributes of the authenticated user's profile.

        Required permission: NAMESPACE:{namespace}:PROFILE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles/privateCustomAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_my_private_custom_attributes(
        self,
        *,
        body: dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates my private custom attributes

        Updates the private custom attributes of the authenticated user's profile. The body must be a JSON object.

        Required permission: NAMESPACE:{namespace}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles/privateCustomAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_my_zip_code(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[UserZipCode]:
        """Retrieves my zip code

        Retrieves the zip code from the authenticated user's profile.

        Required permission: NAMESPACE:{namespace}:PROFILE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles/zipCode"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserZipCode.from_dict)

    async def update_my_zip_code(
        self,
        *,
        body: UserZipCodeUpdate | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[UserZipCode]:
        """Updates my zip code

        Updates the zip code in the authenticated user's profile.

        Required permission: NAMESPACE:{namespace}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/me/profiles/zipCode"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserZipCode.from_dict)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfileInfo]:
        """Retrieves user profile

        Retrieves the profile of the specified user.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PROFILE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfileInfo.from_dict)

    async def update(
        self,
        *,
        user_id: str,
        body: UserProfileUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfileInfo]:
        """Updates user profile

        Updates the profile of the specified user. Language format: `en`, `en-US`. Timezone: IANA format, e.g. `Asia/Shanghai`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfileInfo.from_dict)

    async def create(
        self,
        *,
        user_id: str,
        body: UserProfileCreate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfileInfo]:
        """Creates user profile

        Creates a profile for the specified user. Language format: `en`, `en-US`. Timezone: IANA format, e.g. `Asia/Shanghai`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PROFILE [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfileInfo.from_dict)

    async def get_custom_attributes(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves user custom attributes

        Retrieves the custom attributes of the specified user's profile.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles/customAttributes"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_custom_attributes(
        self,
        *,
        user_id: str,
        body: dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates custom attributes for a user

        Updates the custom attributes of the specified user's profile. The body must be a JSON object.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles/customAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_public(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfilePublicInfo]:
        """Retrieves public user profile info

        Retrieves the public profile of the specified user.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles/public"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePublicInfo.from_dict)

    async def update_status(
        self,
        *,
        user_id: str,
        body: UserProfileStatusUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfileInfo]:
        """Updates user profile status

        Updates the status of the specified user's profile to `ACTIVE` or `INACTIVE`.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/users/{userId}/profiles/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfileInfo.from_dict)


class AdminProfilesResource:
    """Admin profiles endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_by_public_id(
        self,
        *,
        public_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfileInfo]:
        """Retrieves user profile by public ID

        Retrieves a user profile by its public ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:PROFILE [READ]

        Args:
            namespace: Game namespace
            public_id: User public id
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/profiles/byPublicId"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("publicId", public_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfileInfo.from_dict)

    async def bulk_get_public(
        self,
        *,
        body: UserProfileBulkRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserProfilePublicInfo]]:
        """Retrieves public user profile info by user IDs

        Retrieves public user profile information for a list of user IDs. Accepts up to 100 user IDs per request.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/profiles/public"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [UserProfilePublicInfo.from_dict(x) for x in d]
        )

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Retrieves user profile

        Retrieves the profile of the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def update(
        self,
        *,
        user_id: str,
        body: UserProfileAdmin | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Updates user profile

        Updates the profile of the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def delete(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Deletes user profile

        Deletes the profile of the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)

    async def get_custom_attributes(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves user custom attributes

        Retrieves the custom attributes of the specified user's profile.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles/customAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_custom_attributes(
        self,
        *,
        user_id: str,
        body: dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates custom attributes for a user

        Updates the custom attributes of the specified user's profile. The body must be a JSON object.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles/customAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get_private_custom_attributes(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves user private custom attributes

        Retrieves the private custom attributes of the specified user's profile.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles/privateCustomAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_private_custom_attributes(
        self,
        *,
        user_id: str,
        body: dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates private custom attributes for a user

        Updates the private custom attributes of the specified user's profile. The body must be a JSON object.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles/privateCustomAttributes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_status(
        self,
        *,
        user_id: str,
        body: UserProfileStatusUpdate | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UserProfilePrivateInfo]:
        """Updates user profile status

        Updates the status of the specified user's profile to `ACTIVE` or `INACTIVE`.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:PROFILE [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/users/{userId}/profiles/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UserProfilePrivateInfo.from_dict)
