# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CreateBasePolicyRequest,
    CreateBasePolicyResponse,
    CreatePolicyRequest,
    CreatePolicyResponse,
    RetrieveBasePolicyResponse,
    RetrievePoliciesFromBasePolicyResponse,
    RetrievePolicyResponse,
    RetrievePolicyTypeResponse,
    UpdateBasePolicyRequest,
    UpdateBasePolicyResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminBasePoliciesResource:
    """Admin base-policies endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        visible_only: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrieveBasePolicyResponse]]:
        """Retrieves base legal policies in a namespace

        Retrieve base policies in the namespace. Set `limit = -1` to retrieve all records

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            visible_only: Whether to return only visible policies. Defaults to false.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if visible_only is not None:
            builder = builder.with_query_param("visibleOnly", visible_only)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [RetrieveBasePolicyResponse.from_dict(x) for x in d]
        )

    async def create(
        self,
        *,
        body: CreateBasePolicyRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[CreateBasePolicyResponse]:
        """Creates a base legal policy

        Creates a legal policy. Note: the `countryType` field only accepts COUNTRY or COUNTRY_GROUP. COUNTRY_GROUP `countryType` requires the caller to supply `countryGroupName` and `affectedCountries` fields. Policies with COUNTRY_GROUP type cover many countries and apply the same policy to each.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CreateBasePolicyResponse.from_dict)

    async def get(
        self,
        *,
        base_policy_id: str,
        namespace: str | None = None,
    ) -> Result[RetrieveBasePolicyResponse]:
        """Retrieves a base legal policy

        Retrieve a base policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            base_policy_id: BasePolicy Id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrieveBasePolicyResponse.from_dict)

    async def delete(
        self,
        *,
        base_policy_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a base legal policy

        Deletes a base legal policy. Deletion succeeds only if the policy has no published versions and no user has accepted any version.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [DELETE]

        Args:
            base_policy_id: BasePolicy Id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        base_policy_id: str,
        body: UpdateBasePolicyRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UpdateBasePolicyResponse]:
        """Updates a base legal policy

        Updates an existing base policy. Note: the `countryType` field only accepts COUNTRY or COUNTRY_GROUP. COUNTRY_GROUP `countryType` requires the caller to supply `countryGroupName` and `affectedCountries` fields. Policies with COUNTRY_GROUP type cover many countries and apply the same policy to each.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            base_policy_id: BasePolicy Id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UpdateBasePolicyResponse.from_dict)

    async def get_child(
        self,
        *,
        base_policy_id: str,
        country_code: str,
        namespace: str | None = None,
    ) -> Result[RetrievePolicyResponse]:
        """Retrieves a base legal policy for a specific country

        Retrieve a Base Legal Policy based on a Particular Country.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            base_policy_id: BasePolicy Id
            country_code: ISO 3166-1 alpha-2 country code.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}/countries/{countryCode}"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrievePolicyResponse.from_dict)

    async def list_children(
        self,
        *,
        base_policy_id: str,
        namespace: str | None = None,
    ) -> Result[list[RetrievePoliciesFromBasePolicyResponse]]:
        """Retrieves all policies under a base legal policy

        Retrieve all policies from Base Legal Policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            base_policy_id: BasePolicy Id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}/policies"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrievePoliciesFromBasePolicyResponse.from_dict(x) for x in d],
        )

    async def create_child(
        self,
        *,
        base_policy_id: str,
        body: CreatePolicyRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[CreatePolicyResponse]:
        """Creates a policy under a base legal policy

        Creates a policy under a base legal policy. Note: the `countryType` field only accepts COUNTRY or COUNTRY_GROUP. COUNTRY_GROUP policy requires the caller to supply `countryGroupName` and `countries` fields. Policies with COUNTRY_GROUP type cover many countries and apply the same policy to each.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [CREATE]

        Args:
            base_policy_id: BasePolicy Id
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/base-policies/{basePolicyId}/policies"
            )
            .with_bearer_token()
            .with_path_param("basePolicyId", base_policy_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CreatePolicyResponse.from_dict)

    async def list_types(
        self,
        *,
        limit: int,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrievePolicyTypeResponse]]:
        """Retrieves all supported policy types

        Retrieves all supported policy types. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            offset: Number of results to skip for pagination
            limit: Number of results to return
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policy-types"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("limit", limit)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [RetrievePolicyTypeResponse.from_dict(x) for x in d]
        )
