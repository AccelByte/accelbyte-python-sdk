# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelInputValidationConfigVersion,
    ModelInputValidationsPublicResponse,
    ModelInputValidationsResponse,
    ModelInputValidationUpdatePayload,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class InputValidationsResource:
    """Public input-validations endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_by_namespace(
        self,
        *,
        default_on_empty: bool | None = None,
        language_code: str | None = None,
        namespace: str | None = None,
    ) -> Result[ModelInputValidationsPublicResponse]:
        """Public Get Input Validations

        Supported namespace:
        - publisher namespace
        - studio namespace

        Returns the list of input validation configuration.
        &lt;code&gt;regex&lt;/code&gt; parameter will be returned if &lt;code&gt;isCustomRegex&lt;/code&gt; is true. Otherwise, it will be empty.

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            default_on_empty: default true, will return default language if languageCode is empty or language not available
            language_code: Language Code for description
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/inputValidations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if default_on_empty is not None:
            builder = builder.with_query_param("defaultOnEmpty", default_on_empty)
        if language_code is not None:
            builder = builder.with_query_param("languageCode", language_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInputValidationsPublicResponse.from_dict)

    async def get_by_field(
        self,
        *,
        field: str,
        namespace: str | None = None,
    ) -> Result[ModelInputValidationConfigVersion]:
        """Public Get Input Validation by field

        Returns input validation configuration by field.
        Supported namespace:
        - publisher namespace
        - studio namespace

        Args:
            field: Name of the input validation field to get: email, username, displayName, password or avatar
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/inputValidations/{field}"
            )
            .with_bearer_token()
            .with_path_param("field", field)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInputValidationConfigVersion.from_dict)


class AdminInputValidationsResource:
    """Admin input-validations endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_by_namespace(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelInputValidationsResponse]:
        """Admin Get Input Validations

        Returns the list of input validation configuration.
        Supported namespace:
        - publisher namespace
        - studio namespace

        &lt;code&gt;regex&lt;/code&gt; parameter will be returned if &lt;code&gt;isCustomRegex&lt;/code&gt; is true. Otherwise, it will be empty.

        Required permission: ADMIN:NAMESPACE:{namespace}:INPUTVALIDATION [READ]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/inputValidations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelInputValidationsResponse.from_dict)

    async def update_by_namespace(
        self,
        *,
        body: list[ModelInputValidationUpdatePayload] | list[dict[str, Any]],
        namespace: str | None = None,
    ) -> Result[None]:
        """Admin Update Input Validations

        Updates input validation configuration.
        Supported namespace:
        - publisher namespace
        - studio namespace

        Supported &lt;code&gt;field&lt;/code&gt;:
        - displayName
        - password
        - username
        - email
        - avatar

        If &lt;code&gt;isCustomRegex&lt;/code&gt; is set to true, &lt;code&gt;regex&lt;/code&gt; parameter will be used as input validation and the other parameters will be ignored. Otherwise, &lt;code&gt;regex&lt;/code&gt; parameter will be ignored and regex for input validation will be generated based on the combination of the other parameters.
        If &lt;code&gt;allowUnicode&lt;/code&gt; is set to true, unicode regex pattern will be use as the input validation and the other parameters will be ignored.
        Supported &lt;code&gt;letterCase&lt;/code&gt;:
        - lowercase
        - uppercase
        - mixed: uppercase and lowercase
        - any: uppercase and/or lowercase

        To allow flexible non-word special characters, use &lt;code&gt;allowAllSpecialCharacters&lt;/code&gt;.
        If &lt;code&gt;allowAllSpecialCharacters&lt;/code&gt; is set to true, &lt;code&gt;specialCharacters&lt;/code&gt; will be forced to empty.
        Supported &lt;code&gt;specialCharacterLocation&lt;/code&gt;:
        - anywhere
        - middle

        If &lt;code&gt;specialCharacters&lt;/code&gt; is empty, &lt;code&gt;specialCharacterLocation&lt;/code&gt; and &lt;code&gt;maxRepeatingSpecialCharacter&lt;/code&gt; will be ignored.
        &lt;code&gt;minCharType&lt;/code&gt; is used to identify how many required criteria in the regex. The supported criteria are number, letter, special character, and letter case. If set to 0 or 1, all criteria are optional. It can be set as much as the number of criteria enabled.
        If &lt;code&gt;blockedWord&lt;/code&gt; is set by an admin, any user input containing a blocked word will be rejected during account creation, upgrade, or update.
        If &lt;code&gt;avatarConfig&lt;/code&gt; is set, will use this config and skip all the other validation conditions.

        These are the boundary values for string length:
        minLength: 1,
        maxLength: 256

        Required permission: ADMIN:NAMESPACE:{namespace}:INPUTVALIDATION [UPDATE]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/inputValidations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reset_by_namespace(
        self,
        *,
        field: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Admin Reset Input Validations

        Resets input validation to the default input validation configurations.
        Supported namespace:
        - publisher namespace
        - studio namespace

        Required permission: ADMIN:NAMESPACE:{namespace}:INPUTVALIDATION [DELETE]

        Args:
            field: Name of the input validation field to reset: email, username, displayName, password, avatar
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/inputValidations/{field}"
            )
            .with_bearer_token()
            .with_path_param("field", field)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
