# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelAuthenticatorKeyResponse,
    ModelDisableMFARequest,
    ModelEnabledFactorsResponse,
    ModelUserMFAStatusResponse,
    ModelUserMFATokenResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class UserMfaResource:
    """Public user-mfa endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def disable_my_authenticator(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Disables 2FA authenticator for the current user

        Disables the 2FA authenticator for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/authenticator/disable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_authenticator(
        self,
        *,
        code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Enables 2FA authenticator for the current user

        Enables the 2FA authenticator for the current user.

        Prerequisites:
        - Generate a secret key or QR code URI using the authenticator key operation
        - Scan the QR code or enter the secret key in an authenticator app
        - Enter the code shown in the authenticator app

        Args:
            namespace: Game namespace
            code: The time-based one-time password (TOTP) from the authenticator app.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/authenticator/enable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {
            "code": code,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_my_authenticator_key(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelAuthenticatorKeyResponse]:
        """Generates a secret key for a 3rd-party authenticator app

        Generates a secret key for a 3rd-party authenticator app. A QR code URI is also returned so that clients can generate a QR code image.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/authenticator/key"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelAuthenticatorKeyResponse.from_dict)

    async def disable_my_backup_codes(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Disables 2FA backup codes for the current user

        Disables 2FA backup codes for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/backupCode/disable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Retrieves existing backup codes and sends them to the registered email

        Retrieves existing 8-digit backup codes for the current user. Each code is a one-time code and expires after use. The service sends the codes to the linked email address.

        Args:
            namespace: Game namespace
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/backupCodes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Generates new backup codes for the current user

        Generates 8-digit backup codes for the current user. Each code is a one-time code and expires after use. The service sends the codes to the linked email address.

        Args:
            namespace: Game namespace
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/backupCodes"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Enables 2FA backup codes for the current user

        Enables 2FA backup codes for the current user.

        Args:
            namespace: Game namespace
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/backupCodes/enable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def verify_my_challenge(
        self,
        *,
        code: str | None = None,
        factor: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelUserMFATokenResponse]:
        """Verifies a user MFA code and issues an MFA token

        Verifies the user's MFA code and generates an MFA token for the action.

        Args:
            namespace: Game namespace
            code: MFA code
            factor: MFA factor
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/challenge/verify"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {}
        if code is not None:
            form["code"] = code
        if factor is not None:
            form["factor"] = factor
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserMFATokenResponse.from_dict)

    async def send_my_mfa_email(
        self,
        *,
        action: str | None = None,
        language_tag: str | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Sends a one-time code to the registered email for MFA

        Sends a one-time code to the registered email address. Supported actions:
        - ChangePassword
        - DisableMFAEmail

        Args:
            namespace: Game namespace
            action: Sensitive Action
            language_tag: BCP 47 language tag used to localize the email content.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/email/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {}
        if action is not None:
            form["action"] = action
        if language_tag is not None:
            form["languageTag"] = language_tag
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def disable_my_email(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Disables 2FA email for the current user

        Disables 2FA email for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/email/disable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_email(
        self,
        *,
        code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Enables 2FA email for the current user

        Enables 2FA email for the current user.

        Args:
            namespace: Game namespace
            code: The one-time code sent to the registered email address.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/email/enable"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {
            "code": code,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my_enabled(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelEnabledFactorsResponse]:
        """Lists 2FA factors enabled for the current user

        Returns the 2FA factors currently enabled for the current user.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/factor"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelEnabledFactorsResponse.from_dict)

    async def set_my_default(
        self,
        *,
        factor: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Sets the default 2FA factor for the current user

        Sets the specified 2FA factor as the default for the current user.

        Args:
            namespace: Game namespace
            factor: The 2FA method to set as default.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/factor"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        form: dict[str, Any] = {
            "factor": factor,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my_status(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelUserMFAStatusResponse]:
        """Retrieves the current user's 2FA status

        Returns the 2FA status of the current user.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v4/public/namespaces/{namespace}/users/me/mfa/status"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserMFAStatusResponse.from_dict)


class AdminUserMfaResource:
    """Admin user-mfa endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def disable(
        self,
        *,
        user_id: str,
        body: ModelDisableMFARequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Disables 2FA for a user

        Disables 2FA for a user. When no factor is given, the operation disables all 2FA methods.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [DELETE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/admin/namespaces/{namespace}/users/{userId}/mfa/disable"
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

    async def disable_my_authenticator(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
    ) -> Result[None]:
        """Disables 2FA authenticator for the current user

        Disables the 2FA authenticator for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/authenticator/disable"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_authenticator(
        self,
        *,
        code: str,
    ) -> Result[None]:
        """Enables 2FA authenticator for the current user

        Enables the 2FA authenticator for the current user.

        Prerequisites:
        - Generate a secret key or QR code URI using the authenticator key operation
        - Scan the QR code or enter the secret key in an authenticator app
        - Enter the code shown in the authenticator app

        Args:
            code: The time-based one-time password (TOTP) from the authenticator app.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/authenticator/enable"
            )
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "code": code,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_my_authenticator_key(
        self,
    ) -> Result[ModelAuthenticatorKeyResponse]:
        """Generates a secret key for a 3rd-party authenticator app

        Generates a secret key for a 3rd-party authenticator app. A QR code URI is also returned so that clients can generate a QR code image.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/authenticator/key"
            )
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelAuthenticatorKeyResponse.from_dict)

    async def disable_my_backup_codes(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
    ) -> Result[None]:
        """Disables 2FA backup codes for the current user

        Disables 2FA backup codes for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/backupCode/disable"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
    ) -> Result[None]:
        """Retrieves backup codes and sends them to the registered email

        Retrieves 8-digit backup codes for the current user. Each code is a one-time code and expires after use.

        Args:
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/backupCodes")
            .with_bearer_token()
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
    ) -> Result[None]:
        """Generates backup codes for the current user

        Generates 8-digit backup codes for the current user. Each code is a one-time code and expires after use.

        Args:
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/backupCodes"
            )
            .with_bearer_token()
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_backup_codes(
        self,
        *,
        language_tag: str | None = None,
    ) -> Result[None]:
        """Enables 2FA backup codes for the current user

        Enables 2FA backup codes for the current user.

        Args:
            language_tag: Language tag for email notification
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/backupCodes/enable"
            )
            .with_bearer_token()
        )
        if language_tag is not None:
            builder = builder.with_query_param("languageTag", language_tag)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def verify_my_challenge(
        self,
        *,
        code: str | None = None,
        factor: str | None = None,
    ) -> Result[ModelUserMFATokenResponse]:
        """Verifies a user MFA code and issues an MFA token

        Verifies the user's MFA code and generates an MFA token.

        Args:
            code: MFA code
            factor: MFA factor
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/admin/users/me/mfa/challenge/verify"
            )
            .with_bearer_token()
        )
        form: dict[str, Any] = {}
        if code is not None:
            form["code"] = code
        if factor is not None:
            form["factor"] = factor
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserMFATokenResponse.from_dict)

    async def send_my_mfa_email(
        self,
        *,
        action: str | None = None,
        language_tag: str | None = None,
    ) -> Result[None]:
        """Sends a one-time code to the registered email for MFA

        Sends a one-time code to the registered email address. Supported actions:
        - ChangePassword
        - DisableMFAEmail

        Args:
            action: Sensitive Action
            language_tag: BCP 47 language tag used to localize the email content.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/email/code")
            .with_bearer_token()
        )
        form: dict[str, Any] = {}
        if action is not None:
            form["action"] = action
        if language_tag is not None:
            form["languageTag"] = language_tag
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def disable_my_email(
        self,
        *,
        body: ModelDisableMFARequest | dict[str, Any],
    ) -> Result[None]:
        """Disables 2FA email for the current user

        Disables 2FA email for the current user.

        **Note**: `mfaToken` is required when all of the following are true:
        - The **SENSITIVE_MFA_AUTH_ENABLED** environment variable is enabled
        - **Two-Factor Authentication** is enabled in the client
        - The user has already enabled MFA
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/email/disable"
            )
            .with_bearer_token()
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def enable_my_email(
        self,
        *,
        code: str,
    ) -> Result[None]:
        """Enables 2FA email for the current user

        Enables 2FA email for the current user.

        Args:
            code: The one-time code sent to the registered email address.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/email/enable"
            )
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "code": code,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my_enabled(self) -> Result[ModelEnabledFactorsResponse]:
        """Lists 2FA factors enabled for the current user

        Returns the 2FA factors currently enabled for the current user.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/factor")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelEnabledFactorsResponse.from_dict)

    async def set_default(
        self,
        *,
        factor: str,
    ) -> Result[None]:
        """Sets the default 2FA factor for the current user

        Sets the specified 2FA factor as the default for the current user.

        Args:
            factor: Method
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/factor")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "factor": factor,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_my_status(self) -> Result[ModelUserMFAStatusResponse]:
        """Retrieves the current admin user's 2FA status

        Returns the 2FA status of the current user.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v4/admin/users/me/mfa/status")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelUserMFAStatusResponse.from_dict)
