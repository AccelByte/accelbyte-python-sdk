# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelAgeRestrictionRequest,
    ModelAgeRestrictionResponse,
    ModelCountryAgeRestrictionV3Request,
    ModelCountryV3Response,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AgeRestrictionsResource:
    """Public age-restrictions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        country_code: str,
        namespace: str | None = None,
    ) -> Result[ModelCountryV3Response]:
        """Retrieves age restriction settings for a country

        Get age restriction by country code. It will always get by publisher namespace

        Args:
            country_code: ISO 3166-1 alpha-2 country code to look up age restrictions for.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/public/namespaces/{namespace}/agerestrictions/countries/{countryCode}"
            )
            .with_bearer_token()
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCountryV3Response.from_dict)


class AdminAgeRestrictionsResource:
    """Admin age-restrictions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelAgeRestrictionResponse]:
        """Retrieves age restriction status for a namespace

        Returns the age restriction configuration for the specified namespace, including whether age restriction is active and the minimum age threshold.

        Required permission: ADMIN:NAMESPACE:{namespace}:AGERESTRICTION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/agerestrictions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelAgeRestrictionResponse.from_dict)

    async def update(
        self,
        *,
        body: ModelAgeRestrictionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelAgeRestrictionResponse]:
        """Updates age restriction configuration for a namespace

        Updates the age restriction configuration for the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:AGERESTRICTION [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/agerestrictions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelAgeRestrictionResponse.from_dict)

    async def list_countries(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[ModelCountryV3Response]]:
        """Lists country age restrictions for a namespace

        Returns the age restriction settings for each country in the specified namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:AGERESTRICTION [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/agerestrictions/countries"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [ModelCountryV3Response.from_dict(x) for x in d]
        )

    async def update_country(
        self,
        *,
        country_code: str,
        body: ModelCountryAgeRestrictionV3Request | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelCountryV3Response]:
        """Updates age restriction for a specific country

        Updates the age restriction setting for a specific country in the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:AGERESTRICTION [UPDATE]

        Args:
            country_code: ISO 3166-1 alpha-2 country code.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/agerestrictions/countries/{countryCode}"
            )
            .with_bearer_token()
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelCountryV3Response.from_dict)
