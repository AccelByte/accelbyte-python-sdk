# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RetrievePolicyPublicResponse,
    RetrieveSimplePolicyPublicResponse,
    UpdatePolicyRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PoliciesResource:
    """Public policies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_countries(self) -> Result[list[str]]:
        """Retrieves countries that have active legal policies

        Retrieve List of Countries that have Active and Visible Legal Policies.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/policies/countries/list"
            )
            .with_basic_auth()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def list_all(
        self,
        *,
        country_code: str,
        default_on_empty: bool | None = None,
        policy_type: str | None = None,
        tags: str | None = None,
        visible_only: bool | None = None,
    ) -> Result[list[RetrievePolicyPublicResponse]]:
        """Retrieves the latest active policies for a country

        Retrieves the active latest policies for a country. Filter results by policy type or tags; set defaultOnEmpty to true to fall back to the default country-specific policy when the requested country has no active policies.

        Args:
            country_code: ISO 3166-1 alpha-2 country code.
            default_on_empty: If true, returns the default country-specific policy when no active policies exist for the requested country.
            policy_type: Filters results by policy type. Omit to return all policy types.
            tags: Comma-separated list of tags to filter policies by.
            visible_only: If true, returns only policies visible to end users.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/policies/countries/{countryCode}"
            )
            .with_basic_auth()
            .with_path_param("countryCode", country_code)
        )
        if default_on_empty is not None:
            builder = builder.with_query_param("defaultOnEmpty", default_on_empty)
        if policy_type is not None:
            builder = builder.with_query_param("policyType", policy_type)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if visible_only is not None:
            builder = builder.with_query_param("visibleOnly", visible_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrievePolicyPublicResponse.from_dict(x) for x in d],
        )

    async def list_my_country(
        self,
        *,
        always_include_default: bool | None = None,
        default_on_empty: bool | None = None,
        policy_type: str | None = None,
        tags: str | None = None,
        visible_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrievePolicyPublicResponse]]:
        """Retrieves the latest active policies for a namespace and country

        Retrieves active latest policies for the namespace, using the country from the user token. Filter by policy type or tags; set defaultOnEmpty to true to fall back to the default country-specific policy. Set alwaysIncludeDefault to true to always include default policies alongside country-specific ones.

        Args:
            namespace: Game namespace
            always_include_default: If true, always includes default policies alongside country-specific ones in the response.
            default_on_empty: If true, returns the default country-specific policy when no active policies exist for the user's country.
            policy_type: Filters results by policy type. Omit to return all policy types.
            tags: Comma-separated list of tags to filter policies by.
            visible_only: If true, returns only policies visible to end users.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/policies/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if always_include_default is not None:
            builder = builder.with_query_param(
                "alwaysIncludeDefault", always_include_default
            )
        if default_on_empty is not None:
            builder = builder.with_query_param("defaultOnEmpty", default_on_empty)
        if policy_type is not None:
            builder = builder.with_query_param("policyType", policy_type)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if visible_only is not None:
            builder = builder.with_query_param("visibleOnly", visible_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrievePolicyPublicResponse.from_dict(x) for x in d],
        )

    async def list_v1(
        self,
        *,
        country_code: str,
        always_include_default: bool | None = None,
        default_on_empty: bool | None = None,
        policy_type: str | None = None,
        tags: str | None = None,
        visible_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrievePolicyPublicResponse]]:
        """Retrieves the latest active policies for a namespace and country

        Retrieves active latest policies for the specified namespace and country. Filter by policy type or tags; set defaultOnEmpty to true to fall back to the default country-specific policy. Set alwaysIncludeDefault to true to always include default policies alongside country-specific ones.

        Args:
            country_code: ISO 3166-1 alpha-2 country code.
            namespace: Game namespace
            always_include_default: If true, always includes default policies alongside country-specific ones in the response.
            default_on_empty: If true, returns the default country-specific policy when no active policies exist for the requested country.
            policy_type: Filters results by policy type. Omit to return all policy types.
            tags: Comma-separated list of tags to filter policies by.
            visible_only: If true, returns only policies visible to end users.
        """
        warnings.warn(
            "list_v1 is deprecated: use list() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/policies/namespaces/{namespace}/countries/{countryCode}"
            )
            .with_basic_auth()
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if always_include_default is not None:
            builder = builder.with_query_param(
                "alwaysIncludeDefault", always_include_default
            )
        if default_on_empty is not None:
            builder = builder.with_query_param("defaultOnEmpty", default_on_empty)
        if policy_type is not None:
            builder = builder.with_query_param("policyType", policy_type)
        if tags is not None:
            builder = builder.with_query_param("tags", tags)
        if visible_only is not None:
            builder = builder.with_query_param("visibleOnly", visible_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrievePolicyPublicResponse.from_dict(x) for x in d],
        )

    async def list(
        self,
        *,
        country_code: str,
        client_id: str,
        namespace: str | None = None,
    ) -> Result[list[RetrieveSimplePolicyPublicResponse]]:
        """Retrieves the latest active policies for a namespace and country (v2)

        Lists all active policies for the registration page, including both optional and mandatory documents, filtered by namespace, country, and client. The service resolves results per-client and includes country-specific and default policies based on the configuration.

        Args:
            country_code: ISO 3166-1 alpha-2 country code.
            namespace: Game namespace
            client_id: OAuth client ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/v2/public/policies/namespaces/{namespace}/countries/{countryCode}"
            )
            .with_basic_auth()
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("clientId", client_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveSimplePolicyPublicResponse.from_dict(x) for x in d],
        )


class AdminPoliciesResource:
    """Admin policies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def delete(
        self,
        *,
        policy_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a country-specific policy

        Deletes a policy. Deletion succeeds only if the policy is not the default and no user has accepted any version under it.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [DELETE]

        Args:
            namespace: Game namespace
            policy_id: ID of the policy to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/{policyId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyId", policy_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        policy_id: str,
        body: UpdatePolicyRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a country-specific policy

        Update country-specific and country-group policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            policy_id: ID of the policy to update.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/{policyId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyId", policy_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def set_default(
        self,
        *,
        policy_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Sets a policy as the default

        Update a policy to be the default.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            policy_id: ID of the policy to set as default.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/{policyId}/default"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyId", policy_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
