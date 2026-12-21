# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AddCountryGroupRequest,
    AddCountryGroupResponse,
    CountryGroupObject,
    RetrieveCountryGroupResponse,
    RetrieveTimeResponse,
    UpdateCountryGroupRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LocaleResource:
    """Public locale endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_time(self) -> Result[RetrieveTimeResponse]:
        """Retrieves server time

        Returns the current server time as an ISO 8601 timestamp. Useful for clock synchronisation and validating time-sensitive operations.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/basic/v1/public/misc/time")
            .with_basic_auth()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrieveTimeResponse.from_dict)

    async def list_languages(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Lists languages

        Lists all supported languages available in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/misc/languages"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def list_time_zones(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[str]]:
        """Lists time zones

        Lists all supported time zones available in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/public/namespaces/{namespace}/misc/timezones"
            )
            .with_basic_auth()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)


class AdminLocaleResource:
    """Admin locale endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_country_groups(
        self,
        *,
        group_code: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrieveCountryGroupResponse]]:
        """Lists country groups

        Lists country groups in the namespace. Returns all country groups if `groupCode` is not specified.

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [READ]

        Args:
            namespace: Game namespace
            group_code: GroupCode, only accept alphabet and whitespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/countrygroups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if group_code is not None:
            builder = builder.with_query_param("groupCode", group_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveCountryGroupResponse.from_dict(x) for x in d],
        )

    async def add_country_group(
        self,
        *,
        body: AddCountryGroupRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[AddCountryGroupResponse]:
        """Adds a country group

        Adds a new country group to the namespace. Country codes must follow ISO 3166-1 alpha-2.

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/countrygroups"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AddCountryGroupResponse.from_dict)

    async def update_country_group(
        self,
        *,
        country_group_code: str,
        body: UpdateCountryGroupRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[CountryGroupObject]:
        """Updates a country group

        Updates a country group. The group identified by `countryGroupCode` must already exist. To update only `countryGroupName`, omit `countries` or pass an empty array. To update only `countries`, omit `countryGroupName` or pass a blank value.

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [UPDATE]

        Args:
            country_group_code: GroupCode, only accept alphabet and whitespace
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/countrygroups/{countryGroupCode}"
            )
            .with_bearer_token()
            .with_path_param("countryGroupCode", country_group_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CountryGroupObject.from_dict)

    async def delete_country_group(
        self,
        *,
        country_group_code: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a country group

        Deletes a country group by its country group code. Typically used to remove test data.

        Required permission: ADMIN:NAMESPACE:{namespace}:MISC [DELETE]

        Args:
            country_group_code: GroupCode, only accept alphabet and whitespace
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/countrygroups/{countryGroupCode}"
            )
            .with_bearer_token()
            .with_path_param("countryGroupCode", country_group_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_languages(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[dict[str, str]]:
        """Lists languages

        Lists all supported languages available in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/languages"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def list_time_zones(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[str]]:
        """Lists time zones

        Lists all supported time zones available in the namespace.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/basic/v1/admin/namespaces/{namespace}/misc/timezones"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)
