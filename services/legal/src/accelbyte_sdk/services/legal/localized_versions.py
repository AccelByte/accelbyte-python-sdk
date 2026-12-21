# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    CreateLocalizedPolicyVersionRequest,
    CreateLocalizedPolicyVersionResponse,
    RetrieveLocalizedPolicyVersionPublicResponse,
    RetrieveLocalizedPolicyVersionResponse,
    UpdateLocalizedPolicyVersionRequest,
    UpdateLocalizedPolicyVersionResponse,
    UploadLocalizedPolicyVersionAttachmentResponse,
    UploadPolicyVersionAttachmentRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class LocalizedVersionsResource:
    """Public localized-versions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_global(
        self,
        *,
        localized_policy_version_id: str,
    ) -> Result[RetrieveLocalizedPolicyVersionPublicResponse]:
        """Retrieves a localized policy version

        Retrieves a specific localized policy version, including the parent policy version and base policy version.

        Args:
            localized_policy_version_id: ID of the localized policy version to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/localized-policy-versions/{localizedPolicyVersionId}"
            )
            .with_basic_auth()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, RetrieveLocalizedPolicyVersionPublicResponse.from_dict
        )

    async def get(
        self,
        *,
        localized_policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[RetrieveLocalizedPolicyVersionPublicResponse]:
        """Retrieves a localized policy version for a namespace

        Retrieves a specific localized policy version within the namespace, including the parent policy version and base policy version.

        Args:
            localized_policy_version_id: ID of the localized policy version to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/namespaces/{namespace}/localized-policy-versions/{localizedPolicyVersionId}"
            )
            .with_basic_auth()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, RetrieveLocalizedPolicyVersionPublicResponse.from_dict
        )


class AdminLocalizedVersionsResource:
    """Admin localized-versions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def delete(
        self,
        *,
        localized_policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a localized policy version

        Deletes a localized policy version. Deletion succeeds only if the parent policy version is not active and no user has accepted the localized version.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [DELETE]

        Args:
            localized_policy_version_id: ID of the localized policy version to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/versions/{localizedPolicyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[list[RetrieveLocalizedPolicyVersionResponse]]:
        """Retrieves localized versions of a country-specific policy

        Retrieve versions of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to retrieve localized versions for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/versions/{policyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveLocalizedPolicyVersionResponse.from_dict(x) for x in d],
        )

    async def create(
        self,
        *,
        policy_version_id: str,
        body: CreateLocalizedPolicyVersionRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[CreateLocalizedPolicyVersionResponse]:
        """Creates a localized version of a country-specific policy

        Create a version of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [CREATE]

        Args:
            namespace: Game namespace
            policy_version_id: ID of the policy version to create a localized version under.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/versions/{policyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("policyVersionId", policy_version_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, CreateLocalizedPolicyVersionResponse.from_dict)

    async def get(
        self,
        *,
        localized_policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[RetrieveLocalizedPolicyVersionResponse]:
        """Retrieves a localized version of a country-specific policy

        Retrieve a version of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            localized_policy_version_id: ID of the localized policy version to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/{localizedPolicyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrieveLocalizedPolicyVersionResponse.from_dict)

    async def update(
        self,
        *,
        localized_policy_version_id: str,
        body: UpdateLocalizedPolicyVersionRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UpdateLocalizedPolicyVersionResponse]:
        """Updates a localized version of a country-specific policy

        Update a version of a particular country-specific policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            localized_policy_version_id: ID of the localized policy version to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/{localizedPolicyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, UpdateLocalizedPolicyVersionResponse.from_dict)

    async def generate_upload_url(
        self,
        *,
        localized_policy_version_id: str,
        body: UploadPolicyVersionAttachmentRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[UploadLocalizedPolicyVersionAttachmentResponse]:
        """Requests a pre-signed URL for uploading a policy attachment

        Requests a pre-signed URL for uploading an attachment for a particular localized version of a base policy.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [CREATE]

        Args:
            localized_policy_version_id: ID of the localized policy version to attach a document to.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/{localizedPolicyVersionId}/attachments"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, UploadLocalizedPolicyVersionAttachmentResponse.from_dict
        )

    async def set_default(
        self,
        *,
        localized_policy_version_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Sets a localized policy version as the default

        Update a localized version policy to be the default.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            localized_policy_version_id: ID of the localized policy version to set as default.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/localized-policy-versions/{localizedPolicyVersionId}/default"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
