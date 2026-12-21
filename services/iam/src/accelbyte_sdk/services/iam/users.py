# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonDistinctPlatformResponse,
    AccountcommonListUsersWithPlatformAccountsResponse,
    AccountcommonPermissionsV1,
    AccountcommonUserInformation,
    AccountcommonUserLinkedPlatformsResponse,
    AccountcommonUserPlatforms,
    AccountCreateTestUserRequest,
    AccountCreateTestUsersRequest,
    AccountCreateTestUsersResponse,
    AccountCreateUserRequest,
    AccountCreateUserResponse,
    AccountUpgradeHeadlessAccountRequest,
    AccountUpgradeHeadlessAccountWithVerificationCodeForwardRequest,
    AccountUpgradeHeadlessAccountWithVerificationCodeRequest,
    AccountUserResponse,
    ModelAddUserRoleV4Request,
    ModelAdminBulkUserRequest,
    ModelBanCreateRequest,
    ModelBanUpdateRequest,
    ModelBulkAccountTypeUpdateRequest,
    ModelCheckValidUserIDRequest,
    ModelCreateJusticeUserResponse,
    ModelCursorGetUserRequest,
    ModelCursorGetUserResponse,
    ModelEmailUpdateRequest,
    ModelForgotPasswordRequest,
    ModelForgotPasswordResponse,
    ModelForgotPasswordWithoutNamespaceRequest,
    ModelGetBulkUserBansRequest,
    ModelGetLinkHeadlessAccountConflictResponse,
    ModelGetPublisherUserResponse,
    ModelGetUserBanSummary,
    ModelGetUserBanV3Response,
    ModelGetUserMapping,
    ModelGetUserMappingV1,
    ModelGetUsersResponseWithPagination,
    ModelInvitationHistoryResponse,
    ModelInviteUserRequest,
    ModelInviteUserRequestV3,
    ModelInviteUserResponse,
    ModelLinkHeadlessAccountRequest,
    ModelLinkingHistoryResponseWithPagination,
    ModelLinkPlatformAccountRequest,
    ModelLinkPlatformAccountWithProgressionRequest,
    ModelListBulkUserPlatformsResponse,
    ModelListEmailAddressRequest,
    ModelListInvitationHistoriesV4Response,
    ModelListUserInformationResult,
    ModelListUserResponse,
    ModelListUserRolesV4Response,
    ModelListValidUserIDResponse,
    ModelLoginHistoriesResponse,
    ModelNamespaceInvitationHistoryUserV4Response,
    ModelNamespaceRoleRequest,
    ModelOneTimeCodeLinkRedirectionResponse,
    ModelPermissionDeleteRequest,
    ModelPlatformInviteAcceptRequest,
    ModelPlatformInviteAcceptResponse,
    ModelPlatformInviteCheckRequest,
    ModelPlatformInviteCheckResponse,
    ModelPlatformInviteUserRequest,
    ModelPlatformInviteUserResponse,
    ModelPlatformUserIDRequest,
    ModelPlatformUserIDRequestV1,
    ModelPublicInviteUserRequest,
    ModelPublicOpenIDUserInfoResponse,
    ModelPublicUserInformationResponse,
    ModelPublicUserUpdateRequest,
    ModelReAuthRequest,
    ModelRemoveUserRoleV4Request,
    ModelResetPasswordRequest,
    ModelSearchUsersResponseWithPagination,
    ModelSendRegisterVerificationCodeRequest,
    ModelSendVerificationCodeRequest,
    ModelSendVerificationLinkRequest,
    ModelTokenThirdPartyLinkStatusResponse,
    ModelUpdateUserDeletionStatusRequest,
    ModelUpdateUserStatusRequest,
    ModelUpgradeHeadlessAccountV3Request,
    ModelUpgradeHeadlessAccountWithVerificationCodeRequest,
    ModelUserBanResponse,
    ModelUserCreateRequest,
    ModelUserCreateResponse,
    ModelUserDeletionStatusResponse,
    ModelUserIdentityUpdateRequest,
    ModelUserIDsRequest,
    ModelUserInputValidationRequest,
    ModelUserInputValidationResponse,
    ModelUserInvitation,
    ModelUserMFAStatusResponse,
    ModelUserPasswordUpdateV3Request,
    ModelUserPlatformLinkHistories,
    ModelUserPlatformMetadata,
    ModelUserProfileUpdateAllowStatus,
    ModelUserPublicInfoResponse,
    ModelUserResponse,
    ModelUsersPlatformInfosRequest,
    ModelUsersPlatformInfosResponse,
    ModelUserStateResponse,
    ModelUsersUpdateRequest,
    ModelUserUpdateRequest,
    ModelUserVerificationRequest,
    ModelUserVerificationRequestV1,
    ModelVerificationCodeResponse,
    ModelVerifyRegistrationCode,
    ModelVerifyRegistrationCodeResponse,
    ModelWebLinkingResponse,
    ModelWebReauthProcessResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UsersResource:
    """Public users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_linking_status(
        self,
        *,
        request_id: str,
        namespace: str | None = None,
    ) -> Result[ModelReAuthRequest]:
        """Retrieves the async account linking progress status

        Returns the status of an async account linking request. Users can only request their own linking status.

        Args:
            namespace: Game namespace
            request_id: Request ID of the link status
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/requests/{requestId}/async/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("requestId", request_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelReAuthRequest.from_dict)

    async def search(
        self,
        *,
        by: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        platform_by: str | None = None,
        platform_id: str | None = None,
        query: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelPublicUserInformationResponse]:
        """Searches for users by display name, username, or third-party display name

        Search all users on the specified namespace that match the query on these fields: display name, unique display name, username or by 3rd party display name.
        The query length must be between 3 and 30 characters. For email address queries (i.e. contains '@'), the allowed length is 3 to 40 characters. Otherwise, the query returns no results.
        The default limit value is 20.

        ## Searching by 3rd party platform

        **Note: searching by 3rd party platform display name will use exact query, not fuzzy query.**

        Step when searching by 3rd party platform display name:
          1. set **by** to **thirdPartyPlatform**
          2. set **platformId** to the the supported platform ID
          3. set **platformBy** to __platformDisplayName__


        **Supported Platforms:**
        - Steam group (steamnetwork):
                - steam
                - steamopenid
        - PSN group (psn):
                - ps4web
                - ps4
                - ps5
        - XBOX group(xbox):
                - live
                - xblweb
        - Oculus group (oculusgroup):
                - oculus
                - oculusweb
        - Google group (google):
                - google
                - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - oidc platform id

        Note:
        - You can use either platform id or platform group as **platformId** parameter.
        - **Nintendo platform user id**: Append the Environment ID to the NSA ID using a colon separator. e.g kmzwa8awaa:dd1

        ## IP Rate Limit validation

        This operation has IP rate limit validation, which activates when triggered excessively from the same IP address (returns 429).
        The default rule: 10 max requests per 30 seconds (per unique IP address).

        To mitigate unexpected issues in your implementation, consider these best practices:
        * Delay searching if the player continues typing in the search box, and only use the latest input provided.
        * Prevent players from double-clicking or making repeated clicks within a short time frame.

        Args:
            namespace: Game namespace
            by: Search by given attribute, possible values are displayName, uniqueDisplayName, username, and thirdPartyPlatform
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform_by: Search platformBy given attribute, possible value is platformDisplayName
            platform_id: Third-party platform identifier
            query: Query, can be either display name or username. Max character is 50
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if by is not None:
            builder = builder.with_query_param("by", by)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform_by is not None:
            builder = builder.with_query_param("platformBy", platform_by)
        if platform_id is not None:
            builder = builder.with_query_param("platformId", platform_id)
        if query is not None:
            builder = builder.with_query_param("query", query)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPublicUserInformationResponse.from_dict)

    async def create_v3(
        self,
        *,
        body: ModelUserCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserCreateResponse]:
        """Creates a new user account

        Available Authentication Types:
        1. **EMAILPASSWD**: an authentication type used for new user registration through email.

        **Note**:
          * **uniqueDisplayName**: required when uniqueDisplayNameEnabled/UNIQUE_DISPLAY_NAME_ENABLED is true.
          * **code**: required when mandatoryEmailVerificationEnabled config is true. Refer to the configuration from /iam/v3/public/namespaces/{namespace}/config/{configKey}.

        Country uses ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format: YYYY-MM-DD, e.g. 2019-04-29.
        Supports accepting agreements for the created user; supply the accepted agreements in acceptedPolicies.

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "create_v3 is deprecated: use create() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserCreateResponse.from_dict)

    async def check_availability(
        self,
        *,
        field: str,
        query: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Checks whether a user account field value is available

        Checks whether a user account field value is available.
        Supported fields:
        - displayName
        - uniqueDisplayName
        - username

        If the request includes an access token, the check excludes that user's own value, so a user can reuse their existing value when updating their account.

        Response codes:
        - Available: 404 (not found)
        - Not available: 204 (no content)

        Args:
            namespace: Game namespace
            field: The field to check availability for.
            query: The value to check availability for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/availability"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("field", field)
        builder = builder.with_query_param("query", query)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def send_verification_code(
        self,
        *,
        body: ModelSendRegisterVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a verification code to a new account's email address

        Validates the email address in the request. If the address is already in use, returns 409. If available, sends a verification code to the email address.
        Verify the code using the  operation.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/code/request"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def validate_registration_code(
        self,
        *,
        body: ModelVerifyRegistrationCode | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelVerifyRegistrationCodeResponse]:
        """Verifies the registration code

        Verify the registration code

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelVerifyRegistrationCodeResponse.from_dict)

    async def request_password_reset(
        self,
        *,
        body: ModelForgotPasswordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Requests a password reset code

        **Special note for publisher-game scenario:**
        Game clients should pass the game namespace path parameter; publisher clients should pass the publisher namespace path parameter.
        The password reset code is sent to the publisher account's email address.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/forgot"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def validate_input(
        self,
        *,
        body: ModelUserInputValidationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserInputValidationResponse]:
        """Validates user input against configured validation rules

        Validates user input fields against the configured validation rules and profanity filter (if enabled). The namespace must be a publisher namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/input/validation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserInputValidationResponse.from_dict)

    async def get_invitation(
        self,
        *,
        invitation_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserInvitation]:
        """Retrieves a user invitation

        Validates a user invitation. Returns 404 when not found or when the invitation has expired.

        Args:
            invitation_id: Invitation ID, should follow UUID version 4 without hyphen
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/invite/{invitationId}"
            )
            .with_bearer_token()
            .with_path_param("invitationId", invitation_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserInvitation.from_dict)

    async def create_from_invitation_v3(
        self,
        *,
        invitation_id: str,
        body: ModelUserCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserCreateResponse]:
        """Creates a user account from an invitation

        Creates a user with the roles specified in the invitation, using the submitted data.
        Users can log in after the submission is complete.
        Available Authentication Types:
        EMAILPASSWD: an authentication type used for new user registration through email.

        **Note**:
          * **uniqueDisplayName**: required when uniqueDisplayNameEnabled/UNIQUE_DISPLAY_NAME_ENABLED is true.

        Country uses ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format: YYYY-MM-DD, e.g. 2019-04-29.

        Args:
            invitation_id: Invitation ID, should follow UUID version 4 without hyphen
            namespace: Game namespace
        """
        warnings.warn(
            "create_from_invitation_v3 is deprecated: use create_from_invitation() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/invite/{invitationId}"
            )
            .with_bearer_token()
            .with_path_param("invitationId", invitation_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserCreateResponse.from_dict)

    async def set_my(
        self,
        *,
        body: ModelPublicUserUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Updates the current user's profile

        Updates the current user profile based on the provided fields. A single request can update one or more fields.
        Supported fields: `country`, `displayName`, `languageTag`, `dateOfBirth`, `avatarUrl`, `userName`.
        Country uses ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format: YYYY-MM-DD, e.g. 2019-04-29.
        **Response logic when updating email address:**
        - When updating a verified email address, `newEmailAddress` receives the new email address.
        - When updating an unverified email address, `oldEmailAddress` and `emailAddress` hold the new email address.
        - When updating an email address that was previously verified and updated, `oldEmailAddress` and `emailAddress` show the previously verified address; `newEmailAddress` shows the newest address.

        **Important notes:**
        Provided for clients without PATCH support.
        If the client supports PATCH, use [PATCH] /iam/v3/public/namespaces/{namespace}/users/me instead.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def update_my_v3(
        self,
        *,
        body: ModelPublicUserUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Updates the current user's profile

        Updates the current user profile based on the provided fields. A single request can update one or more fields.
        Supported fields: `country`, `displayName`, `languageTag`, `dateOfBirth`, `avatarUrl`, `userName`.
        Country uses ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format: YYYY-MM-DD, e.g. 2019-04-29.
        **Response logic when updating email address:**
        - When updating a verified email address, `newEmailAddress` receives the new email address.
        - When updating an unverified email address, `oldEmailAddress` and `emailAddress` hold the new email address.
        - When updating an email address that was previously verified and updated, `oldEmailAddress` and `emailAddress` show the previously verified address; `newEmailAddress` shows the newest address.

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "update_my_v3 is deprecated: use update_my() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def send_my_verification_code(
        self,
        *,
        body: ModelSendVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a verification code to the current user's email address

        Sends a verification code to the current user's email address.
        Available contexts:
        1. **`UserAccountRegistration`**
                Used for verifying an email address during user account registration. Returns 409 if the email address is already verified.
                **_This is the default context if the Context field is empty._**
        2. **`UpdateEmailAddress`**
                Used to verify the user before updating their email address (without checking whether the email address is already verified).
        3. **`upgradeHeadlessAccount`**
                Used when the email address should be automatically verified on upgrading a headless account.
                The operation returns 409 if the email address is already in use by another account (returns 409).

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/code/request"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def validate_code(
        self,
        *,
        body: ModelUserVerificationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Validates or consumes a verification code for the current user

        Redeems a verification code to verify the user's contact address. Consumes the code when `validateOnly` is false.
        Available contact type: **email**.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upgrade_and_validate_my(
        self,
        *,
        body: ModelUpgradeHeadlessAccountWithVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Verifies or consumes a code to upgrade a headless account

        Upgrades a headless account by linking it with an email address and password. If validateOnly is false, also consumes the code and verifies the email address.
        This is a shortcut for upgrading a headless account and verifying the email address in a single call. After upgrade, the user can log in using the email address and password.
        Optionally updates user data fields immediately after the upgrade. Supported user data fields:
        - displayName
        - dateOfBirth: format YYYY-MM-DD, e.g. 2019-04-29
        - country: format ISO3166-1 alpha-2 two letter, e.g. US

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/headless/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def start_upgrade_my_v3(
        self,
        *,
        body: ModelUpgradeHeadlessAccountV3Request | dict[str, Any],
        need_verification_code: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Upgrades a headless account to a full account with email

        When `NeedVerificationCode` is true, the operation sends a verification code to the email address. Verify the code using the /iam/v3/public/namespaces/{namespace}/users/me/code/verify operation.

        Args:
            namespace: Game namespace
            need_verification_code: Default false, will send verification code to email if true
        """
        warnings.warn(
            "start_upgrade_my_v3 is deprecated: use start_upgrade_my() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/headless/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if need_verification_code is not None:
            builder = builder.with_query_param(
                "needVerificationCode", need_verification_code
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def update_my_password(
        self,
        *,
        body: ModelUserPasswordUpdateV3Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the current user's password

        Changes the current user's account password.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def create_from_publisher(
        self,
        *,
        target_namespace: str,
        namespace: str | None = None,
    ) -> Result[ModelCreateJusticeUserResponse]:
        """Creates a game namespace user from a publisher account

        Create Justice User from Publisher User information. It will check first if Justice User on target namespace already exist.

        Args:
            namespace: Game namespace
            target_namespace: The game namespace to create the user in.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/justice/{targetNamespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("targetNamespace", target_namespace)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCreateJusticeUserResponse.from_dict)

    async def link_platform_account(
        self,
        *,
        platform_id: str,
        ticket: str,
        app_id: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Links the current user's account to a third-party platform

        **Prerequisite:**
        Set up platform client configuration for the specific `platformId`. Configure the namespace service URL.
        ## Supported platforms:
        - **steam**: The ticket's value is the binary ticket returned by Steam.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The ticket's value is URL generated by Steam on web authentication
        - **facebook**: The ticket's value is the authorization code returned by Facebook OAuth
        - **google**: The ticket's value is the authorization code returned by Google OAuth
        - **googleplaygames**: The ticket's value is the authorization code returned by Google play games OAuth
        - **oculus**: The ticket's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The ticket's value is the authorization code returned by Twitch OAuth.
        - **android**: The ticket's value is the Android's device ID
        - **ios**: The ticket's value is the iOS's device ID.
        - **apple**: The ticket's value is the authorization code returned by Apple OAuth.
        - **device**: Every device that doesn't run Android or iOS falls into the device platform category. The ticket's value is the device's ID.
        - **discord**: The ticket's value is the authorization code returned by Discord OAuth.
        - **ps4web**: The ticket's value is the authorization code returned by PSN OAuth.
        - **ps4**: The ticket's value is the authorization code returned by PSN OAuth.
        - **ps5**: The ticket's value is the authorization code returned by PSN OAuth.
        - **xblweb**: The ticket's value is the authorization code returned by XBox Live OAuth.
        - **live**: The ticket's value is the XSTS token.
        - **awscognito**: The ticket's value is the aws cognito access token (JWT).
        - **epicgames**: The ticket's value is an access-token or authorization code obtained from Epicgames EOS Account Service.
        - **nintendo**: The ticket's value is the id_token returned by Nintendo OAuth.
        - **netflix**: The ticket's value is GAT (Gamer Access Token) returned by Netflix backend.
        - **snapchat**: The ticket's value is authorization code returned by Snapchat OAuth.
        - **for specific generic oauth (OIDC)**: The platform_token's value should be the same type as created OIDC auth type whether it is auth code, idToken or bearerToken.

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            code_verifier: RFC 7636 PKCE code verifier. Required when the platform authorization code was requested with a code_challenge, as the Discord Social SDK does by default on Android and Meta Quest. Must be 43 to 128 unreserved characters. Also accepted as code_verifier.
            redirect_uri: [Special case for ps4web and xblweb platform] The same redirectUri as when the client request authorization code. The redirectUri when client request auth code need to be exactly same with redirectUri when IAM requesting exchange token to the Platform (ps4web, xblweb)
            ticket: Ticket from platform, not contain whitespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "ticket": ticket,
        }
        if app_id is not None:
            form["appId"] = app_id
        if code_verifier is not None:
            form["codeVerifier"] = code_verifier
        if redirect_uri is not None:
            form["redirectUri"] = redirect_uri
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def unlink_platform_all(
        self,
        *,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unlinks the current user's account from a platform across all namespaces

        Unlinks the current user's account from a third-party platform across all namespaces.
        Platforms form account groups; you can use either a platform ID or platform group as the platformId path parameter.
        Example: to unlink a Steam account, you can use steamnetwork, steam, or steamopenid as the platformId.


        **Supported Platforms:**
        - Steam group (steamnetwork):
        - steam
        - steamopenid
        - PSN group (psn):
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox):
        - live
        - xblweb
        - Oculus group (oculusgroup):
        - oculus
        - oculusweb
        - Google group (google):
        - google
        - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - oidc platform id

        Note:
        - You can use either platform id or platform group as **platformId** parameter.
        - **Nintendo platform user id**: NSA ID must be appended with the Environment ID using a colon separator. e.g kmzwa8awaa:dd1

        Unlinking a platform account associated with a group:
        Unlinking a platform account in a group will also unlink all other accounts in that group.
        Example: unlinking from ps4 will also unlink ps5 and ps4web.

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/all"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def force_link_platform(
        self,
        *,
        platform_id: str,
        ticket: str,
        app_id: str | None = None,
        code_verifier: str | None = None,
        redirect_uri: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Links the current user's account to a platform, overriding any existing link.

        Force-links the current user's account to a platform.
        If this platform account is already linked to another user account, the operation force-links it and removes the platform from the conflicting user across all enrolled namespaces.
        If the current user has already linked (or linked and unlinked) to this platform with a different platform account, linking is not allowed.
        ## Supported platforms:
        - **steam**: The platform_token's value is the binary ticket returned by Steam.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The platform_token's value is URL generated by Steam on web authentication
        - **facebook**: The platform_token's value is the authorization code returned by Facebook OAuth
        - **google**: The platform_token's value is the authorization code returned by Google OAuth
        - **googleplaygames**: The platform_token's value is the authorization code returned by Google play games OAuth
        - **oculus**: The platform_token's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The platform_token's value is the authorization code returned by Twitch OAuth.
        - **discord**: The platform_token's value is the authorization code returned by Discord OAuth
        - **android**: The device_id is the Android's device ID
        - **ios**: The device_id is the iOS's device ID.
        - **apple**: The platform_token's value is the authorization code returned by Apple OAuth.(We will use this code to generate APP token)
        - **device**: Every device that does'nt run Android and iOS is categorized as a device. The device_id is the device's ID.
        - **justice**: The platform_token's value is the designated user's access token.
        - **epicgames**: The platform_token's value is an access-token obtained from Epicgames EOS Account Service.
        - **ps4**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **ps5**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **nintendo**: The platform_token's value is the id_token returned by Nintendo OAuth.
        - **awscognito**: The platform_token's value is the aws cognito access token or id token (JWT).
        - **live**: The platform_token's value is xbox XSTS token
        - **xblweb**: The platform_token's value is code returned by xbox after login
        - **netflix**: The platform_token's value is GAT (Gamer Access Token) returned by Netflix backend
        - **snapchat**: The platform_token's value is the authorization code returned by Snapchat OAuth.
        - **for specific generic oauth (OIDC)**: The platform_token's value should be the same type as created OIDC auth type whether it is auth code, idToken or bearerToken.

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            code_verifier: RFC 7636 PKCE code verifier. Required when the platform authorization code was requested with a code_challenge, as the Discord Social SDK does by default on Android and Meta Quest. Must be 43 to 128 unreserved characters. Also accepted as code_verifier.
            redirect_uri: The same redirectUri as when the client requested the authorization code. Only read together with codeVerifier, and required by platforms that verify the redirect URI at token exchange. Defaults to the redirect URI configured on the platform client when omitted
            ticket: Token from platform auth
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/force"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "ticket": ticket,
        }
        if app_id is not None:
            form["appId"] = app_id
        if code_verifier is not None:
            form["codeVerifier"] = code_verifier
        if redirect_uri is not None:
            form["redirectUri"] = redirect_uri
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_platform_web_link(
        self,
        *,
        platform_id: str,
        client_id: str | None = None,
        redirect_uri: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelWebLinkingResponse]:
        """Generates a third-party platform login URL for web account linking

        Generates a third-party platform login page URL, which redirects to the establish linking operation after login.
        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            client_id: OAuth client ID
            redirect_uri: The redirect URI for the client after authentication.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/link"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        if client_id is not None:
            builder = builder.with_query_param("clientId", client_id)
        if redirect_uri is not None:
            builder = builder.with_query_param("redirectUri", redirect_uri)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelWebLinkingResponse.from_dict)

    async def handle_web_auth_callback(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Creates the third-party platform account link after the authorization redirect.

        Called by the third-party platform after redirect to complete the account linking process.
        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            code: Authorization code from third party
            state: State from third party redirect
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/link/establish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        builder = builder.with_query_param("state", state)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def resolve_web_auth_redirect(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelReAuthRequest]:
        """Processes the third-party web link callback and returns link status

        Processes a third-party account link and returns the link status directly rather than redirecting to the original page.
        The **state** parameter comes from the response of `/users/me/platforms/{platformId}/web/link`.
        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            code: Authorization code from third party
            state: The state value returned by the web link generation operation.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/link/process"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "state": state,
        }
        if code is not None:
            form["code"] = code
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelReAuthRequest.from_dict)

    async def get_platform_web_reauth(
        self,
        *,
        platform_id: str,
        operation: str,
        client_id: str | None = None,
        redirect_uri: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelWebLinkingResponse]:
        """Initiate Platform Web Re-authentication

        Generates a redirect to a third party login page for re-authentication purpose.

        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            platform_id: Platform ID
            client_id: Client ID
            redirect_uri: Redirect URI
            operation: Re-auth operation. 			**GDPR**: obtain a **gdpr_token** cookie after re-authentication completes.  			**LINK**: perform a platform account link.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/reauth"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        if client_id is not None:
            builder = builder.with_query_param("clientId", client_id)
        if redirect_uri is not None:
            builder = builder.with_query_param("redirectUri", redirect_uri)
        builder = builder.with_query_param("operation", operation)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelWebLinkingResponse.from_dict)

    async def process_platform_web_reauth_callback(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Platform Web Re-auth Callback

        Callback endpoint for the third party to redirect to after authentication to complete the re-auth flow on the IAM side.

        The re-auth flow inside IAM depends on the **operation** parameter passed to &lt;code&gt;GET /users/me/platforms/{platformId}/web/reauth&lt;/code&gt; endpoint.
        For **operation=GDPR**, the **gdpr_token** cookie is set in the response headers on success.

        After completing the re-auth flow, it will redirect to the **redirectUri** defined when calling the &lt;code&gt;GET /users/me/platforms/{platformId}/web/reauth&lt;/code&gt; endpoint.

        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            platform_id: Platform ID
            code: Authorization code from third party
            state: State from third party redirect
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/reauth/establish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        builder = builder.with_query_param("state", state)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def process_platform_web_reauth_redirect(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelWebReauthProcessResponse]:
        """Complete Platform Web Re-auth

        Completes the re-auth flow on the IAM side and returns the result directly instead of redirecting to the **redirectUri** defined when calling the &lt;code&gt;GET /users/me/platforms/{platformId}/web/reauth&lt;/code&gt; endpoint.

        The re-auth flow inside IAM depends on the **operation** parameter passed to &lt;code&gt;GET /users/me/platforms/{platformId}/web/reauth&lt;/code&gt; endpoint.
        For **operation=GDPR**, the **gdpr_token** cookie is set in the response headers on success.

        Supported platforms:
        - ps4web
        - xblweb
        - steamopenid
        - epicgames
        - facebook
        - twitch
        - google
        - apple
        - snapchat
        - discord
        - amazon
        - oculusweb

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            platform_id: Platform ID
            code: Authorization code from third party
            state: State, comes from the response of <code>GET /users/me/platforms/{platformId}/web/reauth</code> endpoint
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/me/platforms/{platformId}/web/reauth/process"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "state": state,
        }
        if code is not None:
            form["code"] = code
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelWebReauthProcessResponse.from_dict)

    async def list_linked_platforms(
        self,
        *,
        body: ModelUsersPlatformInfosRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUsersPlatformInfosResponse]:
        """Retrieves users' basic info and linked third-party platform info

        Note:
                1. the max count of user ids in the request is 100
                2. if platform id is not empty, the result will only contain the corresponding platform infos
                3. if platform id is empty, the result will contain all the supported platform infos

        __Supported 3rd platforms:__

        * __PSN(ps4web, ps4, ps5)__
          * account id
          * display name
          * avatar
        * __Xbox(live, xblweb)__
          * xuid or pxuid
          * display name
        * __Steam(steam, steamopenid)__
          * steam id
          * display name
          * avatar
        * __EpicGames(epicgames)__
          * epic account id
          * display name

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/platforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUsersPlatformInfosResponse.from_dict)

    async def reset_password(
        self,
        *,
        body: ModelResetPasswordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Resets a user's password

        Resets a user's password using a verification code.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/reset"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_bans(
        self,
        *,
        user_id: str,
        active_only: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserBanV3Response]:
        """Retrieves ban records for a user

        Retrieves ban records for a user, with offset/limit pagination.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: Filter ban based on the ban status. If you set this, only active ban returned
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserBanV3Response.from_dict)

    async def list_distinct_active_platform_accounts(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[AccountcommonDistinctPlatformResponse]:
        """Retrieves distinct platform accounts linked to a user

        Retrieves distinct platform accounts linked to a user. The operation groups results by platform; for each platform, the service returns the oldest linked account.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/distinctPlatforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonDistinctPlatformResponse.from_dict)

    async def get_information(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[AccountcommonUserInformation]:
        """Retrieves a user's profile and linked platform accounts

        Retrieves a user's profile and linked platform accounts.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/information"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonUserInformation.from_dict)

    async def get_login_history(
        self,
        *,
        user_id: str,
        after: float | None = None,
        before: float | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoginHistoriesResponse]:
        """Retrieves login history for a user

        Notes:
        - The limit range is 1 to 100.
        - Returns the first page when `after` and `before` parameters are empty.
        - Returns the next page when `after` contains a valid Unix timestamp.
        - Returns the previous page when `before` contains a valid Unix timestamp.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/logins/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLoginHistoriesResponse.from_dict)

    async def list_platform_accounts(
        self,
        *,
        user_id: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        platform_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonUserLinkedPlatformsResponse]:
        """Retrieves platform accounts linked to a user

        Retrieves platform accounts linked to a user.

        **Supported Platforms:**
        - Steam group (steamnetwork):
                - steam
                - steamopenid
        - PSN group (psn):
                - ps4web
                - ps4
                - ps5
        - XBOX group(xbox):
                - live
                - xblweb
        - Oculus group (oculusgroup):
                - oculus
                - oculusweb
        - Google group (google):
                - google
                - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - oidc platform id

        Note:
        - You can use either platform id or platform group as **platformId** parameter.
        - **Nintendo platform user id**: Append the Environment ID to the NSA ID using a colon separator. e.g kmzwa8awaa:dd1

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/platforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if platform_id is not None:
            builder = builder.with_query_param("platformId", platform_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonUserLinkedPlatformsResponse.from_dict)

    async def list_accelbyte_accounts(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[ModelGetUserMapping]]:
        """Retrieves Justice platform accounts for a user

        Retrieves the list of Justice platform accounts for the specified publisher namespace and user.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/platforms/justice"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelGetUserMapping.from_dict(x) for x in d]
        )

    async def force_link_platform_with_progression(
        self,
        *,
        user_id: str,
        body: ModelLinkPlatformAccountWithProgressionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Links a platform account and transfers game progression, overriding any existing link.

        Force-updates another account's platform account relationship to the current user account. Transfers progression from the third-party platform binding account to the current account.
        Requires the same requestID used to check the async status.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/platforms/linkWithProgression"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_publisher(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelGetPublisherUserResponse]:
        """Retrieves the publisher account for a user

        **Restriction:**
        Path Parameter **namespace** must be a game namespace.

        Required permission: NAMESPACE:{namespace}:USER:{userId}:PUBLISHER [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/publisher"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetPublisherUserResponse.from_dict)

    async def validate_password(
        self,
        *,
        user_id: str,
        password: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Validates a user's password

        Validates the user's password.

        **Authentication:**
        The _**userId**_ parameter should match the one in the access token.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            password: User password
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/users/{userId}/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {
            "password": password,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def request_password_reset_global(
        self,
        *,
        body: ModelForgotPasswordWithoutNamespaceRequest | dict[str, Any],
    ) -> Result[ModelForgotPasswordResponse]:
        """Requests a password reset code

        The namespace path parameter is not required; the system resolves the namespace automatically:

        - Premium environment: uses the publisher namespace.
        - Shared Cloud:
          - Admin Portal: the system looks up the user by email.
          - Other clients: the system resolves the namespace from the client ID.

        **Note**:
        - The **clientId** parameter is required in Shared Cloud.
        - The namespace in the response is the publisher/studio namespace.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/public/users/forgot")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelForgotPasswordResponse.from_dict)

    async def get_my(
        self,
        *,
        include_all_platforms: bool | None = None,
    ) -> Result[ModelUserResponse]:
        """Retrieves the current user's profile

        Get my user data

        __Supported 3rd platforms:__

        * __PSN(ps4web, ps4, ps5)__
          * account id
          * display name
          * avatar
        * __Xbox(live, xblweb)__
          * xuid or pxuid
          * display name
        * __Steam(steam, steamopenid)__
          * steam id
          * display name
          * avatar
        * __EpicGames(epicgames)__
          * epic account id
          * display name

        Args:
            include_all_platforms: Include all linked platform infos
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/public/users/me")
            .with_bearer_token()
        )
        if include_all_platforms is not None:
            builder = builder.with_query_param(
                "includeAllPlatforms", include_all_platforms
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def send_verification_code_forward(
        self,
        *,
        body: ModelSendVerificationCodeRequest | dict[str, Any],
    ) -> Result[None]:
        """Sends a verification code using an upgrade token

        Requires the `upgradeToken` in the request.
        Available contexts:
        1. **upgradeHeadlessAccount**
                Used when the email address should be automatically verified on upgrading a headless account. Returns 409 if the email address is already in use by another account.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/users/me/code/request/forward"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my_linking_conflict(
        self,
        *,
        one_time_link_code: str,
    ) -> Result[ModelGetLinkHeadlessAccountConflictResponse]:
        """Retrieves linking conflicts when linking a headless account to a full account

        Note:
        1. The current account must be a full account.
        2. The current account must not link to the headless account's third-party platform.

        After resolving the conflict, call `/iam/v3/public/users/me/headless/linkWithProgression [POST]`.

        Args:
            one_time_link_code: One time linking code
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/users/me/headless/link/conflict"
            )
            .with_bearer_token()
        )
        builder = builder.with_query_param("oneTimeLinkCode", one_time_link_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetLinkHeadlessAccountConflictResponse.from_dict)

    async def link_my_headless_account(
        self,
        *,
        body: ModelLinkHeadlessAccountRequest | dict[str, Any],
    ) -> Result[None]:
        """Links a headless account to the current full account

        Note:
        1. My account should be full account
        2. My account not linked to headless account's third platform.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/users/me/headless/linkWithProgression"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my_link_redirection(
        self,
        *,
        one_time_link_code: str,
    ) -> Result[ModelOneTimeCodeLinkRedirectionResponse]:
        """Retrieves the redirect URI after account linking

        Returns the redirect URI after account linking. Returns 404 if the redirect URI is not found.

        Args:
            one_time_link_code: One-time code used for the account linking redirect.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/iam/v3/public/users/me/link/redirection"
            )
            .with_bearer_token()
        )
        builder = builder.with_query_param("oneTimeLinkCode", one_time_link_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelOneTimeCodeLinkRedirectionResponse.from_dict)

    async def get_my_profile_update_policy(
        self,
    ) -> Result[ModelUserProfileUpdateAllowStatus]:
        """Retrieves profile update status for the current user

        Is for user to get self profile update allow status.
        Note: If the config is not found, this API will return a config with unlimited.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/public/users/me/profileStatus")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserProfileUpdateAllowStatus.from_dict)

    async def send_verification_link(
        self,
        *,
        body: ModelSendVerificationLinkRequest | dict[str, Any],
    ) -> Result[None]:
        """Sends a verification link to the current user's email address

        Sends a verification link to the email address. Does not send if the email address is already verified.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/public/users/me/verify_link/request"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_openid_info(self) -> Result[ModelPublicOpenIDUserInfoResponse]:
        """Retrieves the current user's OpenID Connect user info

        Returns user info matching the OpenID Connect standard. See: https://openid.net/specs/openid-connect-core-1_0.html#UserInfo
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/public/users/userinfo")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPublicOpenIDUserInfoResponse.from_dict)

    async def verify_email(
        self,
        *,
        code: str | None = None,
    ) -> Result[None]:
        """Verifies a user's email using a verification link code

        Verifies a user's email address using the verification code from `/users/me/verify_link/request`.

        Args:
            code: Verification code from the `/users/me/verify_link/request` operation.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/iam/v3/public/users/verify_link/verify"
            )
            .with_bearer_token()
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_by_platform_id(
        self,
        *,
        platform_id: str,
        body: ModelPlatformUserIDRequest | dict[str, Any],
        raw_puid: bool | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonUserPlatforms]:
        """Lists AccelByte user IDs by platform user IDs

        Lists AccelByte user IDs matching the given platform user IDs in the namespace. Accepts 100 or fewer platform user IDs per request.

        Supported platform:
        - steam
        - steamopenid
        - ps4web
        - ps4
        - ps5
        - live
        - xblweb
        - oculus
        - if query by app user id, please set the param `pidType` to `OCULUS_APP_USER_ID`
        - oculusweb
        - facebook
        - google
        - googleplaygames
        - twitch
        - discord
        - apple
        - device
        - justice
        - epicgames
        - nintendo
        - awscognito
        - netflix
        - snapchat
        - oidc platform id

        Note:
        **nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. e.g kmzwa8awaa:dd1
        If the request exceeds the maximum size, the max count will be in response body's messageVariables: 'messageVariables': {'maxCount': '100'}

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            raw_puid: When true, returns raw platform user IDs. When false, the service returns some platform user IDs in encrypted form.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/platforms/{platformId}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        if raw_puid is not None:
            builder = builder.with_query_param("rawPUID", raw_puid)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonUserPlatforms.from_dict)

    async def get_by_platform_user_id(
        self,
        *,
        platform_id: str,
        platform_user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Retrieves a user by platform user ID

        Returns user information for the given platform ID and platform user ID.
        Platforms form account groups; you can use either platform ID or platform group as platformId path parameter.
        For example, for the Steam network platform, you can use steamnetwork, steam, or steamopenid as the platformId path parameter.
        If the target platform is not linked to the current user, returns only public information.
        ----------

        **Supported Platforms:**
        - Steam group (steamnetwork):
                - steam
                - steamopenid
        - PSN group (psn):
                - ps4web
                - ps4
                - ps5
        - XBOX group(xbox):
                - live
                - xblweb
        - Oculus group (oculusgroup):
                - oculus
                - oculusweb
        - Google group (google):
                - google
                - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - oidc platform id

        Note:
        - You can use either platform id or platform group as **platformId** parameter.
        - **Nintendo platform user id**: Append the Environment ID to the NSA ID using a colon separator. e.g kmzwa8awaa:dd1

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            platform_user_id: User identifier on the third-party platform
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/platforms/{platformId}/users/{platformUserId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("platformUserId", platform_user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def create_test(
        self,
        *,
        body: AccountCreateTestUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountCreateUserResponse]:
        """Creates a test user without sending a verification email

        Creates a test user without sending a verification email.

        **Required attributes:**
        - verified: whether this new user is verified
        - authType: possible value is EMAILPASSWD
        - emailAddress: must pass the configured input validation rules
        - username: must pass the configured input validation rules
        - password: must pass the configured input validation rules
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - dateOfBirth: YYYY-MM-DD, e.g. 1990-01-01. Valid values are between 1905-01-01 and the current date.

        **Optional attributes:**
        - displayName: must pass the configured input validation rules

        Also accepts agreed policies for the created user via the acceptedPolicies attribute.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/test_users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountCreateUserResponse.from_dict)

    async def create(
        self,
        *,
        body: AccountCreateUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountCreateUserResponse]:
        """Creates a new user account

        Creates a new user with a unique email address and username.

        **Required attributes:**
        - authType: possible value is EMAILPASSWD
        - emailAddress: must pass the configured input validation rules
        - username: must pass the configured input validation rules
        - password: must pass the configured input validation rules
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - dateOfBirth: YYYY-MM-DD, e.g. 1990-01-01. Valid values are between 1905-01-01 and the current date.
        - uniqueDisplayName: required when uniqueDisplayNameEnabled/UNIQUE_DISPLAY_NAME_ENABLED is true; must pass the configured input validation rules
        - code: required when mandatoryEmailVerificationEnabled is true

        **Optional attributes:**
        - displayName: must pass the configured input validation rules

        Also accepts agreed policies for the created user via the acceptedPolicies attribute.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountCreateUserResponse.from_dict)

    async def create_from_invitation(
        self,
        *,
        invitation_id: str,
        body: AccountCreateUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountCreateUserResponse]:
        """Creates a user account from an invitation

        Creates a user from the roles saved in the invitation and submits the provided data. The user can log in after completing this operation.

        Available authentication types:

        EMAILPASSWD: handles new user registration through email.

        **Note**: `uniqueDisplayName` applies when `uniqueDisplayNameEnabled`/`UNIQUE_DISPLAY_NAME_ENABLED` is true.

        Required attributes:
        - authType: possible value is EMAILPASSWD
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - dateOfBirth: YYYY-MM-DD, e.g. 1990-01-01. Valid values are between 1905-01-01 and the current date.
        - displayName: must pass the configured input validation rules
        - password: must pass the configured input validation rules
        - username: must pass the configured input validation rules

        Args:
            invitation_id: Invitation ID, should follow UUID version 4 without hyphen
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/invite/{invitationId}"
            )
            .with_bearer_token()
            .with_path_param("invitationId", invitation_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountCreateUserResponse.from_dict)

    async def accept_platform_invite(
        self,
        *,
        invitation_id: str,
        body: ModelPlatformInviteAcceptRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelPlatformInviteAcceptResponse]:
        """Creates a user account from an invitation and links a platform account

        Creates the admin account of an invitation created by [PublicCreatePlatformInviteV4], links the platform account of the linking token to it, and finishes the login. It is the platform version of [CreateUserFromInvitationV4]: the account has no password and the email address and display name come from the invitation. Only works in multi-tenant mode for the Admin Portal client, and when admin platform sign up is enabled.

        The linking token must come from the authorize flow. The user is logged in by redirecting to the **`redirectUri`** in the response, which carries the authorization code. The linking token is consumed.

        If the call fails after the account is created, calling it again with the same linking token and invitation finishes the sign up.

        Required attributes:
        - linkingToken: linking token returned by the platform login when the platform account is not linked
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - reachMinimumAge: must be true

        Args:
            invitation_id: Invitation ID, should follow UUID version 4 without hyphen
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/invite/{invitationId}/platform"
            )
            .with_bearer_token()
            .with_path_param("invitationId", invitation_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformInviteAcceptResponse.from_dict)

    async def update_my(
        self,
        *,
        body: ModelPublicUserUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Updates the current user's profile

        Updates the current user's profile. A single request can update one or more fields.

        Supported fields: `country`, `displayName`, `languageTag`, `dateOfBirth`, `avatarUrl`, `userName`.
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - dateOfBirth: YYYY-MM-DD, e.g. 2019-04-29.

        **Email address update response logic:**
        - If the current email has been confirmed, `newEmailAddress` contains the new email address.
        - If the current email is not verified, `emailAddress` and `oldEmailAddress` contain the new email address.
        - If the email was verified and later updated, `emailAddress` and `oldEmailAddress` contain the previously verified email; `newEmailAddress` contains the newest email address.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def update_my_email(
        self,
        *,
        body: ModelEmailUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates the current user's email address

        Updates the current user's email address. Requires a verification code obtained from the code request operation with the `UpdateEmailAddress` context.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/email"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def upgrade_and_validate(
        self,
        *,
        body: AccountUpgradeHeadlessAccountWithVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountUserResponse]:
        """Upgrades a headless account and verifies the email address

        Upgrades a headless account by linking it with an email address, username, and password, and verifies the email address in a single call.

        To get a verification code, use the send verification code operation.

        Optionally updates user data immediately after the upgrade. Supported fields:
        - `displayName`
        - `dateOfBirth`: format YYYY-MM-DD, e.g. 2019-04-29
        - `country`: format ISO3166-1 alpha-2 two letter, e.g. US

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/headless/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountUserResponse.from_dict)

    async def start_upgrade_my(
        self,
        *,
        body: AccountUpgradeHeadlessAccountRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountUserResponse]:
        """Upgrades a headless account to a full account

        Upgrade headless account to full account without verifying email address. Client does not need to provide verification code which sent to email address.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/headless/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountUserResponse.from_dict)

    async def revoke_trusted_device(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes the trusted device for the current user

        (For testing only) Removes the trusted device for the current user. Requires device_token in the cookie.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/device"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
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
    ) -> Result[ModelUserPublicInfoResponse]:
        """Retrieves public information for a user

        Returns only the user's public profile information.

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserPublicInfoResponse.from_dict)

    async def invite_admin(
        self,
        *,
        body: ModelPublicInviteUserRequest | dict[str, Any],
    ) -> Result[ModelInviteUserResponse]:
        """Invites a game studio admin user to a new namespace

        Invites a game studio admin user to a new namespace in multi-tenant mode. Returns an error when multi-tenant mode is not enabled.

        - **`emailAddress`**: email address of the user receiving the invitation
        - **`namespace`**: new namespace to create for the user
        - **`namespaceDisplayName`**: display name of the new namespace
        - **`additionalData`** (optional): UTM parameter data

        Invited users are also assigned the User role by default.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/public/users/invite")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInviteUserResponse.from_dict)

    async def create_platform_invite(
        self,
        *,
        body: ModelPlatformInviteUserRequest | dict[str, Any],
    ) -> Result[ModelPlatformInviteUserResponse]:
        """Creates a game studio invitation from a platform account

        Creates the invitation for a new game studio namespace from a verified platform account. It is the platform version of [PublicInviteUserV4]: the email address comes from the linking token and no invitation email is sent. Only works in multi-tenant mode for the Admin Portal client, and when admin platform sign up is enabled. The call does not consume the linking token.

        - **`linkingToken`**: linking token returned by the platform login when the platform account is not linked
        - **`namespace`**: new namespace to create for the user
        - **`namespaceDisplayName`**: display name of the new namespace
        - **`displayName`** (optional): display name of the user, the name of the platform account is used when empty
        - **`additionalData`** (optional): extra data as a JSON object string, such as UTM parameters

        The display name must pass the input validation rules, and be unique when unique display name is enabled. When it does not, the error carries the checked name in **`messageVariables.displayName`**, so the caller can ask for another one.

        Calling again with the same namespace and the same platform account returns the existing invitation. A platform account keeps one pending invitation: calling with another namespace replaces the earlier invitation and frees its namespace. The invitation can only be accepted with the platform account that created it.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/public/users/invite/platform")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformInviteUserResponse.from_dict)

    async def check_platform_invite(
        self,
        *,
        body: ModelPlatformInviteCheckRequest | dict[str, Any],
    ) -> Result[ModelPlatformInviteCheckResponse]:
        """Checks the account state of a platform account before studio sign up

        Checks what the Admin Portal login website should do with a platform account that is not linked to any account. Only works in multi-tenant mode for the Admin Portal client, and when admin platform sign up is enabled. The call has no side effect and does not consume the linking token.

        - **`linkingToken`**: linking token returned by the platform login when the platform account is not linked

        Result **`status`**:
        - **`new`**: no account uses the email address, the user can sign up a new studio
        - **`link`**: an admin account uses the email address, the user can link the platform account to it by logging in with the password
        - **`taken`**: a non-admin account (for example a player) uses the email address, so sign up is not possible. The email address is not returned.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/users/invite/platform/check"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelPlatformInviteCheckResponse.from_dict)

    async def upgrade_and_validate_forward(
        self,
        *,
        body: AccountUpgradeHeadlessAccountWithVerificationCodeForwardRequest
        | dict[str, Any],
    ) -> Result[None]:
        """Upgrades a headless account and verifies the email address with redirect

        Forward version of the headless account upgrade. Upgrades a headless account by linking it with an email address, username, and password, and verifies the email address in a single call.

        To get a verification code, use the send verification code operation.

        Optionally updates user data immediately after the upgrade when profile fields are included.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/users/me/headless/code/verify/forward"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


class AdminUsersResource:
    """Admin users endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_admins(
        self,
        *,
        after: str | None = None,
        before: str | None = None,
        end_date: str | None = None,
        limit: int | None = None,
        query: str | None = None,
        role_id: str | None = None,
        start_date: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUsersResponseWithPagination]:
        """Lists admin users in a namespace

        Lists all users with admin role (role with `admin_role` set to true).

        Behavior:
        - When query is set, searches users whose email address or display name matches the query.
        - When `roleId` is set, searches users with the specified role.
        - When `startDate` and `endDate` are set, searches users created within that date range.
        - When `startDate` is set, searches users created from that date onward.
        - When `endDate` is set, searches users created up to that date.

        In multi-tenant mode:
        - A super admin searching in the super admin namespace returns all admin users.
        - A super admin searching in a game studio namespace returns all admin users under that namespace.
        - A studio admin searching in their studio namespace returns all admin users in that namespace.

        Returns all admins from all namespaces for callers in the publisher namespace. Otherwise, returns all admins from the path namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            end_date: End Date, format YYYY-MM-DD
            limit: Number of results to return
            query: Query, can be either display name or email address
            role_id: IAM role ID
            start_date: Start Date, format YYYY-MM-DD
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/admins"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if query is not None:
            builder = builder.with_query_param("query", query)
        if role_id is not None:
            builder = builder.with_query_param("roleId", role_id)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUsersResponseWithPagination.from_dict)

    async def list_by_platform_id(
        self,
        *,
        platform_id: str,
        body: ModelPlatformUserIDRequestV1 | dict[str, Any],
        raw_pid: bool | None = None,
        raw_puid: bool | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonUserPlatforms]:
        """Lists user IDs by platform user ID

        Lists AccelByte user IDs matching the given platform user IDs in the namespace.

        Supported platforms:
        - steam
        - steamopenid
        - ps4web
        - ps4
        - ps5
        - live
        - xblweb
        - oculus
        - oculusweb
        - facebook
        - google
        - googleplaygames
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - justice
        - epicgames
        - nintendo
        - awscognito
        - netflix
        - snapchat
        - oidc platform id

        Note:
        **nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            raw_pid: Whether to return raw platform user IDs. When false, the service encrypts some platform user IDs. Deprecated; use `rawPUID` instead.
            raw_puid: Whether to return raw platform user IDs. When false, the service encrypts some platform user IDs.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        if raw_pid is not None:
            builder = builder.with_query_param("rawPID", raw_pid)
        if raw_puid is not None:
            builder = builder.with_query_param("rawPUID", raw_puid)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonUserPlatforms.from_dict)

    async def get_by_platform_user_id(
        self,
        *,
        platform_id: str,
        platform_user_id: str,
        pid_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Retrieves a user by platform user ID

        Retrieves user information by platform ID and platform user ID. Several platforms are grouped under account groups; specify either the platform ID or platform group as the `platformId`.

        Example: for the steam network platform, use steamnetwork, steam, or steamopenid as the `platformId`.

        **Supported platforms:**
        - Steam group (steamnetwork): steam, steamopenid
        - PSN group (psn): ps4web, ps4, ps5
        - XBOX group (xbox): live, xblweb
        - Oculus group (oculusgroup): oculus, oculusweb
        - Google group (google): google, googleplaygames
        - epicgames, facebook, twitch, discord, android, ios, apple, device, nintendo, awscognito, amazon, netflix, snapchat, oidc platform id

        Notes:
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1
        - **Oculus**: to query by app user ID, set the `pidType` parameter to OCULUS_APP_USER_ID (game namespace only).

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            platform_user_id: User identifier on the third-party platform
            pid_type: Platform User ID Type
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/platforms/{platformId}/users/{platformUserId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("platformUserId", platform_user_id)
        )
        if pid_type is not None:
            builder = builder.with_query_param("pidType", pid_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def get_by_email(
        self,
        *,
        email_address: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Retrieves a user by email address

        Retrieves the user who owns the given email address.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            email_address: Email Address, should follow OWASP email format
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if email_address is not None:
            builder = builder.with_query_param("emailAddress", email_address)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def bulk_update(
        self,
        *,
        body: ModelUsersUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates users in bulk

        Updates users in bulk based on the provided data.

        Supported fields:
        - skipLoginQueue

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_get_bans(
        self,
        *,
        body: ModelGetBulkUserBansRequest | dict[str, Any],
        active_only: bool | None = None,
        ban_type: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserBanV3Response]:
        """Retrieves bans for a list of users

        Returns ban records for the specified user IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN:USER [READ]

        Args:
            namespace: Game namespace
            active_only: Filter ban based on the ban status. If you set this, only active ban returned
            ban_type: Ban type to filter results by.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if ban_type is not None:
            builder = builder.with_query_param("banType", ban_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserBanV3Response.from_dict)

    async def bulk_get(
        self,
        *,
        body: ModelAdminBulkUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListUserInformationResult]:
        """Retrieves users by user ID

        Retrieves user information for the given list of user IDs within the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserInformationResult.from_dict)

    async def bulk_get_platforms(
        self,
        *,
        body: ModelUserIDsRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListBulkUserPlatformsResponse]:
        """Retrieves platform information for a list of users

        Retrieves platform information for users by user ID.

        Notes:
        - The limit is 100 users per request.
        - For game namespaces, searches by game user ID; otherwise searches by publisher namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/bulk/platforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListBulkUserPlatformsResponse.from_dict)

    async def list_by_cursor(
        self,
        *,
        body: ModelCursorGetUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelCursorGetUserResponse]:
        """Retrieves users using cursor-based pagination

        1. **Cursor-Based Retrieval**
                Fetches user records ordered by `created_at` ASC, `user_id` ASC for stable pagination.
                Pagination uses a cursor consisting of `created_at` and `user_id`.
        2. **Field Selection**
                By default, only the user ID is returned.
                To include additional fields, specify them under the fields parameter.
                ***Supported fields***: ['created_at', 'email_address']
                ***Note***: The service silently ignores unsupported fields.
        3. **Cursor Mechanics**
                The cursor consists of `created_at` and `user_id` from the last retrieved record.
                The next page fetches records strictly after the provided cursor.
                Records sharing the same `created_at` value as the cursor are excluded to prevent duplication.
        4. **Usage**
                For the first request, omit the cursor.
                When the data array is empty, all available records have been retrieved.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/cursor"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCursorGetUserResponse.from_dict)

    async def invite_v3(
        self,
        *,
        body: ModelInviteUserRequestV3 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelInviteUserResponse]:
        """Invites a user to the namespace

        Invites an admin or non-admin user to the namespace and optionally assigns a role. The role must apply to the specified namespace. An admin user can only assign roles to namespaces where they have the required permission. When no role is specified, the service assigns only the User role. The invited user also receives the User role by default.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:INVITE [CREATE]

        Args:
            namespace: Game namespace
        """
        warnings.warn(
            "invite_v3 is deprecated: use invite() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/invite"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInviteUserResponse.from_dict)

    async def search_platform_linking_history(
        self,
        *,
        platform_id: str,
        limit: int | None = None,
        offset: int | None = None,
        platform_user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLinkingHistoryResponseWithPagination]:
        """Searches link history for a platform user ID

        If limit is not defined, The default limit is 100

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform_user_id: User identifier on the third-party platform
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/linkhistories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform_user_id is not None:
            builder = builder.with_query_param("platformUserId", platform_user_id)
        builder = builder.with_query_param("platformId", platform_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLinkingHistoryResponseWithPagination.from_dict)

    async def list_users_with_accelbyte_account(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonListUsersWithPlatformAccountsResponse]:
        """Lists users with Justice platform accounts

        **Requires publisher namespace.**

        Returns a list of user IDs and namespaces with their Justice platform accounts. If a user does not have a Justice platform account, the linkedPlatforms field is an empty array.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/platforms/justice"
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
            response.ok, AccountcommonListUsersWithPlatformAccountsResponse.from_dict
        )

    async def search(
        self,
        *,
        by: str | None = None,
        end_date: str | None = None,
        include_total: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        platform_by: str | None = None,
        platform_id: str | None = None,
        query: str | None = None,
        role_ids: str | None = None,
        selected_fields: str | None = None,
        skip_login_queue: bool | None = None,
        start_date: str | None = None,
        tag_ids: str | None = None,
        test_account: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelSearchUsersResponseWithPagination]:
        """Searches users in the namespace

        Searches users in the namespace based on the provided filters.

        - By default, searches all users in the specified namespace.
        - When query is set, searches users whose email address, display name, username, or third-party account partially matches.
        - The query must be 3-30 characters (or 3-40 for email addresses containing '@'); otherwise, the operation returns no results.
        - When startDate and endDate are set, searches users created within that range.
        - When platformId is set and by is 'thirdparty', searches users by the linked platform.
        - When platformBy is set and by is 'thirdparty', searches by platformUserId or platformDisplayName.
        - Default limit is 100.

        Field selection:
        - By default, returns: displayName, authType, createdAt, uniqueDisplayName, deletionStatus, enabled, emailAddress, skipLoginQueue, testAccount.
        - To include additional fields, specify them in the selectedFields parameter.
        - Supported extra fields: country, emailVerified, avatarUrl, enabled.

        In multi-tenant mode, results depend on the admin role and the target namespace type.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
            by: Search by given attribute, possible values are emailAddress, displayName, uniqueDisplayName, username and thirdPartyPlatform
            end_date: End Date, format YYYY-MM-DD
            include_total: A flag whether this request should include total count, default false
            limit: Number of results to return
            offset: Number of results to skip for pagination
            platform_by: Search platformBy given attribute, possible values are platformDisplayName
            platform_id: Third-party platform identifier
            query: Query, can be either email address or display name
            role_ids: Comma separated role ids
            selected_fields: Comma separated selected fields.
            skip_login_queue: Whether to filter users exempted from the login queue. When not set, results include both exempted and non-exempted users.
            start_date: Start Date, format YYYY-MM-DD
            tag_ids: Comma separated tag ids less than 4
            test_account: A flag to filter test account. if testAccount parameter is not defined, search result will include both real and test accounts
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/search"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if by is not None:
            builder = builder.with_query_param("by", by)
        if end_date is not None:
            builder = builder.with_query_param("endDate", end_date)
        if include_total is not None:
            builder = builder.with_query_param("includeTotal", include_total)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if platform_by is not None:
            builder = builder.with_query_param("platformBy", platform_by)
        if platform_id is not None:
            builder = builder.with_query_param("platformId", platform_id)
        if query is not None:
            builder = builder.with_query_param("query", query)
        if role_ids is not None:
            builder = builder.with_query_param("roleIds", role_ids)
        if selected_fields is not None:
            builder = builder.with_query_param("selectedFields", selected_fields)
        if skip_login_queue is not None:
            builder = builder.with_query_param("skipLoginQueue", skip_login_queue)
        if start_date is not None:
            builder = builder.with_query_param("startDate", start_date)
        if tag_ids is not None:
            builder = builder.with_query_param("tagIds", tag_ids)
        if test_account is not None:
            builder = builder.with_query_param("testAccount", test_account)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelSearchUsersResponseWithPagination.from_dict)

    async def bulk_get_by_email(
        self,
        *,
        body: ModelListEmailAddressRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListUserResponse]:
        """Retrieves users by email address in bulk

        Searches for users matching the provided list of email addresses.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/search/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserResponse.from_dict)

    async def get(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Retrieves a user by user ID

        Admin Get User By User Id

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def update_v3(
        self,
        *,
        user_id: str,
        body: ModelUserUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Updates a user

        Updates the specified user with the provided data. A single request can update one or more fields.

        Supported fields: country, displayName, languageTag, dateOfBirth, avatarUrl, userName, tags.

        - Country: ISO 3166-1 alpha-2 format.
        - Date of birth: YYYY-MM-DD format.
        - Tags: array of strings, up to 5, no duplicates. Send an empty array to clear all tags.

        **Email address update behavior:**
        - When the current email is verified, the service sets NewEmailAddress to the new email.
        - When the current email is not verified, the service sets LoginId, OldEmailAddress, and EmailAddress to the new email.
        - When the email was previously verified then updated, LoginId, OldEmailAddress, and EmailAddress hold the verified email and NewEmailAddress holds the new email.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "update_v3 is deprecated: use update() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def list_bans(
        self,
        *,
        user_id: str,
        active_only: bool | None = None,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserBanV3Response]:
        """Retrieves ban records for a user

        Returns ban records. Omit the cursor to start from the first page.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            active_only: Filter ban based on the ban status. If you set this, only active ban returned
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if active_only is not None:
            builder = builder.with_query_param("activeOnly", active_only)
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserBanV3Response.from_dict)

    async def ban(
        self,
        *,
        user_id: str,
        body: ModelBanCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserBanResponse]:
        """Bans a user

        Bans a user with a specific ban type. Retrieve available ban types and reasons from the ban types operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN:USER:{userId} [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/bans"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserBanResponse.from_dict)

    async def get_ban_summary(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelGetUserBanSummary]:
        """Retrieves a summary of ban records for a user

        Retrieves a summary of ban records for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/bans/summary"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserBanSummary.from_dict)

    async def update_ban(
        self,
        *,
        ban_id: str,
        user_id: str,
        body: ModelBanUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserBanResponse]:
        """Enables or disables a ban for a user

        Set ban status for a single user for a specific ban. Retrieve
        user ban and choose the ban ID. Set the form parameter to true/false to enable
        or disable the ban.

        Required permission: ADMIN:NAMESPACE:{namespace}:BAN:USER:{userId} [UPDATE]

        Args:
            ban_id: Identifier of the ban record to update.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/bans/{banId}"
            )
            .with_bearer_token()
            .with_path_param("banId", ban_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserBanResponse.from_dict)

    async def send_verification_code(
        self,
        *,
        user_id: str,
        body: ModelSendVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a verification code to a user

        Sends a verification code to the user's email address.

        Available contexts:
        - **UserAccountRegistration**: Verifies the email address during account registration. Returns 409 if the email address is already verified. This is the default context when the Context field is empty.
        - **UpdateEmailAddress**: Verifies the user before updating their email address (without checking if already verified).
        - **upgradeHeadlessAccount**: Automatically verifies the email address when upgrading a headless account. Returns 409 if the email address is already in use by another user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/code/request"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def validate_code(
        self,
        *,
        user_id: str,
        body: ModelUserVerificationRequestV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Verifies or consumes a verification code for a user

        Verifies and consumes a verification code to confirm the user's contact address. When validateOnly is true, verifies the code without consuming it.

        Available contact types: email, phone.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_verification_codes(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelVerificationCodeResponse]:
        """Retrieves active verification codes for a user

        **[WARNING] For testing purposes only.**

        Retrieves active verification codes for the user. The service generates codes in the following scenarios:
        - After account registration
        - After reset password request
        - After headless account upgrade
        - After email address update request

        Only valid for publisher and studio namespaces.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:CODE [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/codes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelVerificationCodeResponse.from_dict)

    async def get_deletion_status(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserDeletionStatusResponse]:
        """Retrieves deletion status for a user

        Returns the account deletion status for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:DELETIONSTATUS:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/deletion/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserDeletionStatusResponse.from_dict)

    async def update_deletion_status(
        self,
        *,
        user_id: str,
        body: ModelUpdateUserDeletionStatusRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates deletion status for a user

        Updates the account deletion status for the specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:DELETIONSTATUS:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/deletion/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_distinct_active_platform_accounts(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[AccountcommonDistinctPlatformResponse]:
        """Retrieves distinct platform accounts linked to a user

        Retrieves all platform accounts linked to the user. The service groups results by platform with deduplication. When more than one account exists on the same platform, the service returns the oldest linked account.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/distinctPlatforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonDistinctPlatformResponse.from_dict)

    async def upgrade_and_validate(
        self,
        *,
        user_id: str,
        body: ModelUpgradeHeadlessAccountWithVerificationCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Verifies or consumes a verification code

        When validateOnly is false, upgrades the headless account by linking it with the email address and password. After upgrading, the user can sign in using their email address and password. This operation also verifies the email address in the same call. Optionally updates user data fields after account upgrade.
        Supported user data fields:
        - displayName
        - dateOfBirth: format YYYY-MM-DD, e.g. 2019-04-29
        - country: format ISO 3166-1 alpha-2, e.g. US

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/headless/code/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def delete(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a user's information

        [WARNING] Deletes user data directly from the database, bypassing the GDPR deletion flow.

        Required permission: ADMIN:NAMESPACE:{namespace}:INFORMATION:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/information"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_login_history(
        self,
        *,
        user_id: str,
        after: float | None = None,
        before: float | None = None,
        limit: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelLoginHistoriesResponse]:
        """Retrieves login history for a user

        Retrieves login history for the user. Returns the first page when called without a cursor.
        - Limit: 1-100.
        - Use the after parameter with a Unix timestamp for forward pagination.
        - Use the before parameter with a Unix timestamp for backward pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:HISTORY:LOGIN:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/logins/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelLoginHistoriesResponse.from_dict)

    async def update_password(
        self,
        *,
        user_id: str,
        body: ModelUserPasswordUpdateV3Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a user's password

        Update User Password

        Required permission: ADMIN:NAMESPACE:{namespace}:PASSWORD:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def set_permissions(
        self,
        *,
        user_id: str,
        body: AccountcommonPermissionsV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Replaces a user's permissions

        Replaces the user's existing permissions with those specified.
        Schedule contains a cron string or date range (both are UTC, also in cron syntax) to indicate when a permission and action are in effect.
        Both schedule types accept quartz-compatible cron syntax, e.g. * * * * * * *.
        In a ranged schedule, the first element is the start date and the second is the end date.
        When a schedule is defined, the scheduled action must be valid, between 1 and 15, inclusive.
        Syntax reference
        Fields:
        1. Seconds: 0-59 * / , -
        2. Minutes: 0-59 * / , -
        3. Hours: 0-23 * / , -
        4. Day of month: 1-31 * / , - L W
        5. Month: 1-12 JAN-DEC * / , -
        6. Day of week: 0-6 SUN-SAT * / , - L #
        7. Year: 1970-2099 * / , -

        Special characters:
        1. *: all values in the fields, e.g. * in seconds fields indicates every second
        2. /: increments of ranges, e.g. 3-59/15 in the minute field indicate the third minute of the hour and every 15 minutes thereafter
        3. ,: separate items of a list, e.g. MON,WED,FRI in day of week
        4. -: range, e.g. 2010-2018 indicates every year between 2010 and 2018, inclusive
        5. L: last, e.g. When used in the day-of-week field, it allows you to specify constructs such as 'the last Friday' (5L) of a given month. In the day-of-month field, it specifies the last day of the month.
        6. W: business day, e.g. if you were to specify 15W as the value for the day-of-month field, the meaning is: 'the nearest business day to the 15th of the month.'
        7. #: requires a number between one and five. It allows you to specify constructs such as 'the second Friday' of a given month.

        Required permission: ADMIN:NAMESPACE:{namespace}:PERMISSION:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def add_permission(
        self,
        *,
        user_id: str,
        body: AccountcommonPermissionsV1 | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Adds permissions to the user

        Adds the specified permissions to the user's existing permissions.
        Schedule contains a cron string or date range (both are UTC, also in cron syntax) to indicate when a permission and action are in effect.
        Both schedule types accept quartz-compatible cron syntax, e.g. * * * * * * *.
        In a ranged schedule, the first element is the start date and the second is the end date.
        When a schedule is defined, the scheduled action must be valid, between 1 and 15, inclusive.
        Syntax reference
        Fields:
        1. Seconds: 0-59 * / , -
        1. Minutes: 0-59 * / , -
        1. Hours: 0-23 * / , -
        1. Day of month: 1-31 * / , - L W
        1. Month: 1-12 JAN-DEC * / , -
        1. Day of week: 0-6 SUN-SAT * / , - L #
        1. Year: 1970-2099 * / , -

        Special characters:
        1. *: all values in the fields, e.g. * in seconds fields indicates every second
        1. /: increments of ranges, e.g. 3-59/15 in the minute field indicate the third minute of the hour and every 15 minutes thereafter
        1. ,: separate items of a list, e.g. MON,WED,FRI in day of week
        1. -: range, e.g. 2010-2018 indicates every year between 2010 and 2018, inclusive
        1. L: last, e.g. When used in the day-of-week field, it allows you to specify constructs such as 'the last Friday' (5L) of a given month. In the day-of-month field, it specifies the last day of the month.
        1. W: business day, e.g. if you were to specify 15W as the value for the day-of-month field, the meaning is: 'the nearest business day to the 15th of the month.'
        1. #: requires a number between one and five. It allows you to specify constructs such as 'the second Friday' of a given month.

        Required permission: ADMIN:NAMESPACE:{namespace}:PERMISSION:USER:{userId} [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_remove_permissions(
        self,
        *,
        user_id: str,
        body: list[ModelPermissionDeleteRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes user permissions

        Delete User Permission

        Required permission: ADMIN:NAMESPACE:{namespace}:PERMISSION:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/permissions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def remove_permission(
        self,
        *,
        action: int,
        resource: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a permission from a user

        Delete User Permission

        Required permission: ADMIN:NAMESPACE:{namespace}:PERMISSION:USER:{userId} [DELETE]

        Args:
            action: Action (1..15)
            namespace: Game namespace
            resource: Resource Name
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/permissions/{resource}/{action}"
            )
            .with_bearer_token()
            .with_path_param("action", action)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("resource", resource)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_platform_accounts(
        self,
        *,
        user_id: str,
        after: str | None = None,
        before: str | None = None,
        limit: int | None = None,
        platform_id: str | None = None,
        target_namespace: str | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonUserLinkedPlatformsResponse]:
        """Lists platform accounts linked to a user

        Lists platform accounts linked to the user account.

        **Supported Platforms:**
        - Steam group (steamnetwork):
                - steam
                - steamopenid
        - PSN group (psn):
                - ps4web
                - ps4
                - ps5
        - XBOX group(xbox):
                - live
                - xblweb
        - Oculus group (oculusgroup):
                - oculus
                - oculusweb
        - Google group (google):
                - google
                - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - _oidc platform id_

        Note:
        - Specify either the platform ID or platform group as the **platformId** parameter.
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        ## Justice Platform Account
        The permission 'ADMIN:NAMESPACE:{namespace}:JUSTICE:USER:{userId}' [READ] is required to read the linked UserID.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            after: Cursor for forward pagination
            before: Cursor for backward pagination
            limit: Number of results to return
            platform_id: Third-party platform identifier
            target_namespace: Target Namespace, query platform account on specific namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if after is not None:
            builder = builder.with_query_param("after", after)
        if before is not None:
            builder = builder.with_query_param("before", before)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if platform_id is not None:
            builder = builder.with_query_param("platformId", platform_id)
        if target_namespace is not None:
            builder = builder.with_query_param("targetNamespace", target_namespace)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonUserLinkedPlatformsResponse.from_dict)

    async def list_distinct_platform_accounts(
        self,
        *,
        user_id: str,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonDistinctPlatformResponse]:
        """Lists distinct third-party platforms linked to a user

        Retrieves distinct third-party platform accounts linked to the user, grouped by platform. For duplicate platforms, the service returns the oldest linked account.
        ------
        Supported status:
        - LINKED
        - RESTRICTIVELY_UNLINKED
        - UNLINKED
        - ALL

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            status: Link status to filter results by. Valid values: LINKED, RESTRICTIVELY_UNLINKED, UNLINKED, ALL.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/distinct"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonDistinctPlatformResponse.from_dict)

    async def list_accelbyte_accounts(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[list[ModelGetUserMappingV1]]:
        """Lists Justice platform accounts for a user

        Lists Justice platform accounts associated with the given publisher namespace and publisher user ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/justice"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelGetUserMappingV1.from_dict(x) for x in d]
        )

    async def get_mapping(
        self,
        *,
        target_namespace: str,
        user_id: str,
        create_if_not_found: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelGetUserMapping]:
        """Retrieves the namespace user ID mapping for a user

        Retrieves the user ID mapping between publisher and game namespaces.
        If targetNamespace is a publisher namespace, returns the publisher user ID and namespace.
        If targetNamespace is a game namespace, returns the game user ID and namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:JUSTICE:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            target_namespace: Namespace to retrieve the corresponding user ID for.
            user_id: AccelByte user ID
            create_if_not_found: Create target namespace account if not found
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/justice/{targetNamespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("targetNamespace", target_namespace)
            .with_path_param("userId", user_id)
        )
        if create_if_not_found is not None:
            builder = builder.with_query_param("createIfNotFound", create_if_not_found)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelGetUserMapping.from_dict)

    async def create_from_publisher(
        self,
        *,
        target_namespace: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelCreateJusticeUserResponse]:
        """Creates a Justice user from a publisher user

        Create Justice User from Publisher User information. It will check first if Justice User on target namespace already exist.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [CREATE]

        Args:
            namespace: Game namespace
            target_namespace: Namespace in which to create the Justice user.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/justice/{targetNamespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("targetNamespace", target_namespace)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCreateJusticeUserResponse.from_dict)

    async def link_platform_account_forced(
        self,
        *,
        user_id: str,
        body: ModelLinkPlatformAccountRequest | dict[str, Any],
        skip_conflict: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Links a platform account to a user

        Force-links a third-party platform account to a user, bypassing default conflict restrictions.
        By default, the service disallows the following cases:
        - The platform account already links to another user account.
        - The target account previously linked a different account on this platform.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            skip_conflict: Whether to unlink the platform account from its current account and force-link it to this user. Defaults to true.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/link"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        if skip_conflict is not None:
            builder = builder.with_query_param("skipConflict", skip_conflict)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_platform_linking_history(
        self,
        *,
        user_id: str,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserPlatformLinkHistories]:
        """Lists platform link history for a user

        Retrieves the platform link history for a user.

        **Supported Platforms:**
        - Steam group (steamnetwork):
        - steam
        - steamopenid
        - PSN group (psn):
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox):
        - live
        - xblweb
        - Oculus group (oculusgroup):
        - oculus
        - oculusweb
        - Google group (google):
        - google
        - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - _oidc platform id_

        Note:
        - Specify either the platform ID or platform group as the **platformId** parameter.
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/link/histories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        builder = builder.with_query_param("platformId", platform_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserPlatformLinkHistories.from_dict)

    async def unlink_platform_all(
        self,
        *,
        platform_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Unlinks a user's account from a platform across all namespaces

        Unlinks the user's account from a third-party platform across all namespaces.
        Several platforms are grouped under account groups; specify either the platform ID or platform group as the `platformId` path parameter.
        Example: to unlink a steam account, use steamnetwork, steam, or steamopenid as the `platformId`.

        **Supported Platforms:**
        - Steam group (steamnetwork):
        - steam
        - steamopenid
        - PSN group (psn):
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox):
        - live
        - xblweb
        - Oculus group (oculusgroup):
        - oculus
        - oculusweb
        - Google group (google):
        - google
        - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - _oidc platform id_

        Note:
        - Specify either the platform ID or platform group as the **platformId** parameter.
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        Unlinking a platform account associated with a group also unlinks all other platform accounts in that group.
        Example: unlinking from ps4 also unlinks ps5 and ps4web.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/all"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def link_platform_account(
        self,
        *,
        platform_id: str,
        user_id: str,
        ticket: str,
        app_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Links a user's account to a platform

        **Prerequisite:** Platform client configuration must be set up for the specified `platformId`. Specify the Namespace service URL.
        ## Supported platforms:
        - **steam**: The ticket's value is the authentication code returned by Steam.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The ticket's value is the URL generated by Steam on web authentication.
        - **facebook**: The ticket's value is the authorization code returned by Facebook OAuth.
        - **google**: The ticket's value is the authorization code returned by Google OAuth.
        - **googleplaygames**: The ticket's value is the authorization code returned by Google play games OAuth.
        - **oculus**: The ticket's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The ticket's value is the authorization code returned by Twitch OAuth.
        - **android**: The ticket's value is the Android device ID.
        - **ios**: The ticket's value is the iOS device ID.
        - **apple**: The ticket's value is the authorization code returned by Apple OAuth.
        - **device**: Every device that doesn't run Android and iOS is categorized as a device platform. The ticket's value is the device's ID.
        - **discord**: The ticket's value is the authorization code returned by Discord OAuth.
        - **awscognito**: The ticket's value is the AWS Cognito access token (JWT).
        - **epicgames**: The ticket's value is an access token obtained from Epicgames EOS Account Service.
        - **nintendo**: The ticket's value is the authorization code (id_token) returned by Nintendo OAuth.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            ticket: Ticket from platform
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/link"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {
            "ticket": ticket,
        }
        if app_id is not None:
            form["appId"] = app_id
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def delete_platform_linking_restriction(
        self,
        *,
        platform_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes a user's platform linking restriction

        Removes the linking restriction for the user on the specified platform.

        **Supported Platforms:**
        - Steam group (steamnetwork):
        - steam
        - steamopenid
        - PSN group (psn):
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox):
        - live
        - xblweb
        - Oculus group (oculusgroup):
        - oculus
        - oculusweb
        - Google group (google):
        - google
        - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - _oidc platform id_

        Note:
        - Specify either the platform ID or platform group as the **platformId** parameter.
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/link/restrictions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_platform_link_status(
        self,
        *,
        platform_id: str,
        user_id: str,
        platform_token: str,
        app_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelTokenThirdPartyLinkStatusResponse]:
        """Checks the link status of a third-party platform token

        Checks whether the third-party user represented by the platform token is linked to the corresponding user ID.

        ## Supported platforms:
        - **steam**: The platform_token's value is the authentication code returned by Steam.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The platform_token's value is the URL generated by Steam on web authentication.
        - **facebook**: The platform_token's value is the authorization code returned by Facebook OAuth.
        - **google**: The platform_token's value is the authorization code returned by Google OAuth.
        - **googleplaygames**: The platform_token's value is the authorization code returned by Google play games OAuth.
        - **oculus**: The platform_token's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The platform_token's value is the authorization code returned by Twitch OAuth.
        - **discord**: The platform_token's value is the authorization code returned by Discord OAuth.
        - **android**: The device_id is the Android device ID.
        - **ios**: The device_id is the iOS device ID.
        - **apple**: The platform_token's value is the authorization code returned by Apple OAuth.
        - **device**: Every device that doesn't run Android and iOS is categorized as a device. The device_id is the device's ID.
        - **justice**: The platform_token's value is the designated user's access token.
        - **epicgames**: The platform_token's value is an access token obtained from Epicgames EOS Account Service.
        - **ps4**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **ps5**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **nintendo**: The platform_token's value is the authorization code (id_token) returned by Nintendo OAuth.
        - **awscognito**: The platform_token's value is the AWS Cognito access token or ID token (JWT).
        - **live**: The platform_token's value is the Xbox XSTS token.
        - **xblweb**: The platform_token's value is the code returned by Xbox after login.
        - **netflix**: The platform_token's value is the GAT (Gamer Access Token) returned by Netflix.
        - **snapchat**: The platform_token's value is the authorization code returned by Snapchat OAuth.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            platform_token: Authentication token from the third-party platform.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/linkStatus"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        form: dict[str, Any] = {
            "platformToken": platform_token,
        }
        if app_id is not None:
            form["appId"] = app_id
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelTokenThirdPartyLinkStatusResponse.from_dict)

    async def get_platform_account_metadata(
        self,
        *,
        platform_id: str,
        user_id: str,
        cross_namespace: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserPlatformMetadata]:
        """Retrieves platform account metadata for a user

        Retrieves platform account metadata for a user.

        **Supported Platforms:**
        - Steam group (steamnetwork):
                - steam
                - steamopenid
        - PSN group (psn):
                - ps4web
                - ps4
                - ps5
        - XBOX group(xbox):
                - live
                - xblweb
        - Oculus group (oculusgroup):
                - oculus
                - oculusweb
        - Google group (google):
                - google
                - googleplaygames:
        - epicgames
        - facebook
        - twitch
        - discord
        - android
        - ios
        - apple
        - device
        - nintendo
        - awscognito
        - amazon
        - netflix
        - snapchat
        - _oidc platform id_

        Note:
        - Specify either the platform ID or platform group as the **platformId** parameter.
        - **Nintendo platform user ID**: Append the Environment ID to the NSA ID using a colon separator. Example: kmzwa8awaa:dd1

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
            cross_namespace: Whether to search across all namespaces. When true, searches all namespaces and returns the first match. Defaults to false.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/metadata"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        if cross_namespace is not None:
            builder = builder.with_query_param("crossNamespace", cross_namespace)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserPlatformMetadata.from_dict)

    async def set_roles_v3(
        self,
        *,
        user_id: str,
        body: list[ModelNamespaceRoleRequest] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[None]:
        """Replaces the roles assigned to a user

        Replaces the user's roles with those specified.
        An admin user can only assign a role with a namespace if they have the same permission required by the AdminAddUserRoleV4 operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        warnings.warn(
            "set_roles_v3 is deprecated: use set_roles() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_state(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserStateResponse]:
        """Retrieves the state of a user account

        Admin Get User State By User Id

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/state"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserStateResponse.from_dict)

    async def update_status(
        self,
        *,
        user_id: str,
        body: ModelUpdateUserStatusRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Enables or disables a user account

        Enables or disables a user account. Set enabled to true to enable the account or false to disable it.
        When disabling for **Account Disable** purpose, provide a reason:
        - **AdminDeactivateAccount**: when the disable request comes from an admin

        The service ignores the reason field when enabling an account.

        Required permission: ADMIN:NAMESPACE:{namespace}:USERSTATUS:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_trusted_identity(
        self,
        *,
        user_id: str,
        body: ModelUserIdentityUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a user's identity without email notification

        Updates a user's identity (email or password) using a Client Token only, when email notifications are off.
        The service marks the user's email as verified.

        Note:
        - emailAddress and password fields are both optional.
        - At least one field is required.

        Required permission: ADMIN:NAMESPACE:{namespace}:IDENTITY [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/trustly/identity"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def force_verify(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Verifies a user account

        Force-verifies a user account without a verification code.
        Note:
        - namespace: only accepts publisher/studio namespace.
        - userId: only accepts publisher/studio user IDs.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/users/{userId}/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my(self) -> Result[ModelUserResponse]:
        """Retrieves the current user account

        Get my user data
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/admin/users/me")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def list_invitation_histories(
        self,
        *,
        limit: int | None = None,
        namespace: str | None = None,
        offset: int | None = None,
    ) -> Result[ModelListInvitationHistoriesV4Response]:
        """Lists invitation histories for studio namespaces

        Lists all invitation histories for new studio namespaces in multi-tenant mode. Returns an error when multi-tenant mode is not enabled.
        Accepted query parameters: namespace, offset, limit.

        Required permission: ADMIN:USER:INVITE [READ]

        Args:
            limit: Number of results to return
            namespace: Game namespace
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/invitationHistories")
            .with_bearer_token()
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if namespace is not None:
            builder = builder.with_query_param("namespace", namespace)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListInvitationHistoriesV4Response.from_dict)

    async def get_invitation_history(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelInvitationHistoryResponse]:
        """Retrieves invitation history for a specific namespace

        Returns invitation history for a specific new studio namespace in multi-tenant mode. Returns an error when multi-tenant mode is not enabled.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:INVITE [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/invitationHistories"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInvitationHistoryResponse.from_dict)

    async def get_user_invitation_history(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ModelNamespaceInvitationHistoryUserV4Response]:
        """Retrieves user invitation history for a specific namespace

        Returns the list of users' invitation history for a specific new studio namespace in multi-tenant mode. Returns an error when multi-tenant mode is not enabled.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:INVITE [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/invitationHistories/users"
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
            response.ok, ModelNamespaceInvitationHistoryUserV4Response.from_dict
        )

    async def create_test(
        self,
        *,
        body: AccountCreateTestUsersRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountCreateTestUsersResponse]:
        """Creates test users without sending verification emails

        Creates test users without sending verification code emails.

        **Request Body Notes:**
        - **count**: Number of test users to create. Up to 100.
        - **userInfo** (optional):
                - country: ISO3166-1 alpha-2 two letter, e.g. US
        - **`acceptedPolicies`** (optional): List of accepted agreements for the created users.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/test_users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountCreateTestUsersResponse.from_dict)

    async def create(
        self,
        *,
        body: AccountCreateUserRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountCreateUserResponse]:
        """Creates a new user account

        Creates a new user with a unique email address and username.
        **Required attributes:**
        - authType: possible value is EMAILPASSWD
        - emailAddress: Refer to /v3/public/inputValidations for format rules.
        - username: Refer to /v3/public/inputValidations for format rules.
        - password: Refer to /v3/public/inputValidations for format rules.
        - country: ISO3166-1 alpha-2 two letter, e.g. US.
        - dateOfBirth: YYYY-MM-DD, e.g. 1990-01-01. Valid values are between 1905-01-01 and the current date.
        - uniqueDisplayName: Required when uniqueDisplayNameEnabled/UNIQUE_DISPLAY_NAME_ENABLED is true. Refer to /v3/public/inputValidations for format rules.

        **Optional attributes:**
        - displayName: Refer to /v3/public/inputValidations for format rules.
        Supports accepting agreements for the created user; supply the accepted agreements in acceptedPolicies.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountCreateUserResponse.from_dict)

    async def bulk_update_account_type(
        self,
        *,
        body: ModelBulkAccountTypeUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates user account types in bulk.

        Changes the account type for the specified users.
        - set **testAccount** to `true` to mark users as test accounts
        - set **testAccount** to `false` to mark users as default accounts

        Required permission: ADMIN:NAMESPACE:{namespace}:TYPE:USER [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/bulk/accountType"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_check_valid(
        self,
        *,
        body: ModelCheckValidUserIDRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListValidUserIDResponse]:
        """Checks whether user IDs are valid

        Checks whether user IDs exist. Up to 50 user IDs per request.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/bulk/validate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListValidUserIDResponse.from_dict)

    async def update(
        self,
        *,
        user_id: str,
        body: ModelUserUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelUserResponse]:
        """Updates a user's profile

        Updates a user profile based on the provided fields. A single request can update one or more fields.
        Supported fields: `country`, `displayName`, `languageTag`, `dateOfBirth`, `avatarUrl`, `userName`.
        Country uses ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format: YYYY-MM-DD, e.g. 2019-04-29.

        **Response logic when updating email address:**
        - When updating a verified email address, `newEmailAddress` receives the new email address.
        - When updating an unverified email address, `oldEmailAddress` and `emailAddress` hold the new email address.
        - When updating an email address that was previously verified and updated, `oldEmailAddress` and `emailAddress` show the previously verified address; `newEmailAddress` shows the newest address.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)

    async def update_email(
        self,
        *,
        user_id: str,
        body: ModelEmailUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a user's email address

        Updates a user's email address. Requires a valid admin token to verify the admin's identity before updating.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/email"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_mfa_status(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelUserMFAStatusResponse]:
        """Retrieves a user's 2FA status

        Returns the 2FA status for a user.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/mfa/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserMFAStatusResponse.from_dict)

    async def list_roles(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelListUserRolesV4Response]:
        """Lists roles assigned to a user

        List roles assigned to a user

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:USER:* [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserRolesV4Response.from_dict)

    async def set_roles(
        self,
        *,
        user_id: str,
        body: ModelAddUserRoleV4Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListUserRolesV4Response]:
        """Replaces all roles assigned to a user

        Replaces the user's current role assignments with the provided list. An admin user can only assign roles with **assignedNamespaces** if they have the required permission for that role.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:USER:* [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserRolesV4Response.from_dict)

    async def assign_role(
        self,
        *,
        user_id: str,
        body: ModelAddUserRoleV4Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelListUserRolesV4Response]:
        """Adds roles to a user's current role assignments.

        Appends the specified roles to the user's current role assignments. An admin user can only assign roles with **assignedNamespaces** if they have the required permission for that role.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:USER:* [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelListUserRolesV4Response.from_dict)

    async def revoke_role(
        self,
        *,
        user_id: str,
        body: ModelRemoveUserRoleV4Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Removes roles from a user

        Remove a role from user's roles.

        Required permission: ADMIN:NAMESPACE:{namespace}:ROLE:USER:* [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/roles"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def invite(
        self,
        *,
        body: ModelInviteUserRequest | dict[str, Any],
    ) -> Result[ModelInviteUserResponse]:
        """Invites a user and assigns a role

        Invites users to the namespace and assigns a role to them. The role must target a specific namespace. An admin can only assign roles with **`assignedNamespaces`** if they have the required permission.

        - **`emailAddresses`** (required): email addresses to invite
        - **`isAdmin`** (required): whether the invitee should have admin privileges
        - **`namespace`** (optional): target namespace; defaults to the publisher namespace
        - **`roleId`** (optional): role to assign; defaults to the User role
        - **`assignedNamespaces`** (optional): namespaces to assign the role to; only applies when a role is given

        Invited admins are also assigned the User role by default.

        Required permission: ADMIN:USER:INVITE [CREATE]
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/admin/users/invite")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInviteUserResponse.from_dict)

    async def update_my(
        self,
        *,
        body: ModelUserUpdateRequest | dict[str, Any],
    ) -> Result[ModelUserResponse]:
        """Updates the current admin user's profile

        This Endpoint support update user based on given data. **Single request can update single field or multi fields.**
        Supported field {country, displayName, languageTag, dateOfBirth, avatarUrl, userName}
        Country use ISO3166-1 alpha-2 two letter, e.g. US.
        Date of Birth format : YYYY-MM-DD, e.g. 2019-04-29.
        """
        builder = (
            self._sdk.raw()
            .patch(self._sdk.config.base_url() + "/iam/v4/admin/users/me")
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserResponse.from_dict)
