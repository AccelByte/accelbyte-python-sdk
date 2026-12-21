# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AcceptAgreementRequest,
    AcceptAgreementResponse,
    DownloadExportedAgreementsInCSVResponse,
    InitiateExportAgreementsToCSVResponse,
    PagedRetrieveUserAcceptedAgreementResponse,
    RetrieveAcceptedAgreementResponse,
    UserAgreementsResponse,
    UsersAgreementsRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AgreementsResource:
    """Public agreements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def update_consent(
        self,
        *,
        body: list[AcceptAgreementRequest] | list[dict[str, Any]] | None = None,
    ) -> Result[None]:
        """Accepts or revokes marketing preference consent

        Change marketing preference consent.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/public/agreements/localized-policy-versions/preferences"
            )
            .with_bearer_token()
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def accept(
        self,
        *,
        localized_policy_version_id: str,
    ) -> Result[None]:
        """Accepts a localized policy version

        Accepts a legal policy version. Supply with localized version policy id to accept an agreement

        Args:
            localized_policy_version_id: ID of the localized policy version to accept.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/public/agreements/localized-policy-versions/{localizedPolicyVersionId}"
            )
            .with_bearer_token()
            .with_path_param("localizedPolicyVersionId", localized_policy_version_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my_accepted(self) -> Result[list[RetrieveAcceptedAgreementResponse]]:
        """Retrieves the current user's accepted legal agreements

        Retrieve accepted Legal Agreements.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/agreement/public/agreements/policies")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveAcceptedAgreementResponse.from_dict(x) for x in d],
        )

    async def bulk_accept(
        self,
        *,
        body: list[AcceptAgreementRequest] | list[dict[str, Any]] | None = None,
    ) -> Result[AcceptAgreementResponse]:
        """Accepts policy versions in bulk

        Accepts many legal policy versions all at once. Supply with localized version policy id to accept an agreement.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/agreement/public/agreements/policies")
            .with_bearer_token()
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AcceptAgreementResponse.from_dict)


class AdminAgreementsResource:
    """Admin agreements endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def update_consent(
        self,
        *,
        user_id: str,
        body: list[AcceptAgreementRequest] | list[dict[str, Any]] | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates a user's preference consent settings

        Will Update Preference Consent

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/agreement/admin/agreements/localized-policy-versions/preferences/namespaces/{namespace}/userId/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def bulk_get_accepted(
        self,
        *,
        body: UsersAgreementsRequest | dict[str, Any] | None = None,
        namespace: str | None = None,
    ) -> Result[list[UserAgreementsResponse]]:
        """Retrieves accepted legal agreements for a set of users

        Returns all accepted legal agreements for each user, including agreements of game users when the publisher user has a corresponding game account.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/agreements"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [UserAgreementsResponse.from_dict(x) for x in d]
        )

    async def list_accepted(
        self,
        *,
        user_id: str,
        exclude_other_namespaces_policies: bool | None = None,
        namespace: str | None = None,
    ) -> Result[list[RetrieveAcceptedAgreementResponse]]:
        """Retrieves accepted legal agreements for a user

        Will return all accepted Legal Agreements for specified user.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            exclude_other_namespaces_policies: Whether to restrict the query to policies in this namespace only. Defaults to false.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/agreements/policies/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if exclude_other_namespaces_policies is not None:
            builder = builder.with_query_param(
                "excludeOtherNamespacesPolicies", exclude_other_namespaces_policies
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveAcceptedAgreementResponse.from_dict(x) for x in d],
        )

    async def list_users_by_version(
        self,
        *,
        policy_version_id: str,
        convert_game_user_id: bool | None = None,
        keyword: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[PagedRetrieveUserAcceptedAgreementResponse]:
        """Retrieves users who have accepted a specific policy version

        Returns all users who have accepted a specific policy version. Supports offset/limit pagination.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            convert_game_user_id: In the publisher legal scenario, whether to return the publisher user ID instead of the game user ID in the response.
            keyword: Display name or email or username
            limit: Number of results to return
            offset: Number of results to skip for pagination
            policy_version_id: ID of the policy version to filter accepted agreements by.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/agreements/policy-versions/users"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if convert_game_user_id is not None:
            builder = builder.with_query_param(
                "convertGameUserId", convert_game_user_id
            )
        if keyword is not None:
            builder = builder.with_query_param("keyword", keyword)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        builder = builder.with_query_param("policyVersionId", policy_version_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, PagedRetrieveUserAcceptedAgreementResponse.from_dict)

    async def generate_exported_csv_download_url(
        self,
        *,
        export_id: str,
        namespace: str | None = None,
    ) -> Result[DownloadExportedAgreementsInCSVResponse]:
        """Downloads an exported CSV of users' accepted agreements

        Checks the status of an export process. If the export is complete, returns a download URL for the CSV file.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            export_id: ID of the export job to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/agreements/policy-versions/users/export-csv/download"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("exportId", export_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DownloadExportedAgreementsInCSVResponse.from_dict)

    async def start_csv_export(
        self,
        *,
        policy_version_id: str,
        start: str,
        end: str | None = None,
        namespace: str | None = None,
    ) -> Result[InitiateExportAgreementsToCSVResponse]:
        """Starts an export of users' accepted agreements to CSV

        Starts an export of users who have accepted a specific policy version into a CSV file. To check export status once started, use the download operation.

        Required permission: ADMIN:NAMESPACE:{namespace}:LEGAL [READ]

        Args:
            namespace: Game namespace
            end: End time of signing date to retrieve, will use current time if not specified. Using ISO 8601 format yyyy-MM-dd'T'HH:mm:ss'Z', e.g. 2024-01-01T00:00:00Z
            policy_version_id: ID of the policy version to export accepted agreements for.
            start: Start time of signing date to retrieve. Using ISO 8601 format yyyy-MM-dd'T'HH:mm:ss'Z', e.g. 2024-01-01T00:00:00Z
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/agreements/policy-versions/users/export-csv/initiate"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if end is not None:
            builder = builder.with_query_param("end", end)
        builder = builder.with_query_param("policyVersionId", policy_version_id)
        builder = builder.with_query_param("start", start)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, InitiateExportAgreementsToCSVResponse.from_dict)

    async def bulk_accept_on_behalf(
        self,
        *,
        user_id: str,
        client_id: str,
        country_code: str,
        body: list[AcceptAgreementRequest] | list[dict[str, Any]] | None = None,
        publisher_user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[AcceptAgreementResponse]:
        """Accepts a set of policy versions on behalf of a user

        Accepts many legal policy versions all at once. Supply with localized version policy id and user ID to accept an agreement.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEGAL [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            publisher_user_id: AccelByte user ID of the publisher account, used for publisher legal scenarios.
            client_id: OAuth client ID
            country_code: ISO 3166-1 alpha-2 country code to scope the policy acceptance.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/users/{userId}/agreements/policies"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body) if body is not None else {})
        )
        if publisher_user_id is not None:
            builder = builder.with_query_param("publisherUserId", publisher_user_id)
        builder = builder.with_query_param("clientId", client_id)
        builder = builder.with_query_param("countryCode", country_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AcceptAgreementResponse.from_dict)
