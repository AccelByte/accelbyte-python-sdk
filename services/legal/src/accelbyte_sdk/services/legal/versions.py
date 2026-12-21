# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CreatePolicyVersionRequest,
    CreatePolicyVersionResponse,
    RetrievePolicyVersionResponse,
    UpdatePolicyVersionRequest,
    UpdatePolicyVersionResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminVersionsResource:
    """Admin versions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def delete(
        self,
        *,
        policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a version of a policy

        Deletes a policy version. Deletion succeeds only if the version has no publication record and no user has accepted it.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [DELETE]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to delete.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/versions/{policyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        policy_version_id: str,
        body: UpdatePolicyVersionRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UpdatePolicyVersionResponse]:
        """Updates a version of a policy

        Update a particular policy version.

        Required permission: ADMIN:NAMESPACE:*:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to update.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/versions/{policyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UpdatePolicyVersionResponse.from_dict)

    async def publish(
        self,
        *,
        policy_version_id: str,
        should_notify: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Publishes a country-specific policy version

        Manually publish a version of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:*:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to publish.
            should_notify: Whether to notify users when this version goes live.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/versions/{policyVersionId}/latest"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
        )
        if should_notify is not None:
            builder = builder.with_query_param("shouldNotify", should_notify)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def unpublish(
        self,
        *,
        policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Revokes the published status of a policy version

        Removes the published status from a policy version. The revert succeeds only if no user has accepted it.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to revert to draft status.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/versions/{policyVersionId}/unpublish"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        policy_id: str,
        version_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrievePolicyVersionResponse]]:
        """Retrieves versions of a country-specific policy

        Retrieve a version of a particular country specific policy. If version is not provided, the Legal Service will assume caller requesting all versions from country-specific policy.

        Required permission: ADMIN:NAMESPACE:*:LEGAL [READ]

        Args:
            namespace: Game namespace
            policy_id: ID of the policy to retrieve versions for.
            version_id: ID of a specific version to retrieve. Omit to retrieve all versions.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/{policyId}/versions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyId", policy_id)
        )
        if version_id is not None:
            builder = builder.with_query_param("versionId", version_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrievePolicyVersionResponse.from_dict(x) for x in d],
        )

    async def create(
        self,
        *,
        policy_id: str,
        body: CreatePolicyVersionRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[CreatePolicyVersionResponse]:
        """Creates a version of a country-specific policy

        Create a version of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:*:LEGAL [CREATE]

        Args:
            namespace: Game namespace
            policy_id: ID of the policy to create a version under.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/policies/{policyId}/versions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyId", policy_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CreatePolicyVersionResponse.from_dict)
