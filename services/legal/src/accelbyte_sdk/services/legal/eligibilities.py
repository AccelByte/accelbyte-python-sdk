# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    RetrieveUserEligibilitiesIndirectResponse,
    RetrieveUserEligibilitiesResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class EligibilitiesResource:
    """Public eligibilities endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[list[RetrieveUserEligibilitiesResponse]]:
        """Checks the current user's legal eligibility

        Retrieves active policies and their compliance status for the current user. Supports cross-namespace checking: if the user has already accepted a policy in another namespace, that acceptance counts as eligible.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/eligibilities/namespaces/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok,
            lambda d: [RetrieveUserEligibilitiesResponse.from_dict(x) for x in d],
        )

    async def get(
        self,
        *,
        client_id: str,
        country_code: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[RetrieveUserEligibilitiesIndirectResponse]:
        """Checks legal eligibility for a specific user

        Retrieves active policies and their compliance status for a specific user. Supports cross-namespace checking between the game namespace and publisher namespace: if the user has accepted a policy in the publisher namespace, it also counts as eligible in non-publisher namespaces.

        Args:
            client_id: OAuth client ID
            country_code: ISO 3166-1 alpha-2 country code.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/public/eligibilities/namespaces/{namespace}/countries/{countryCode}/clients/{clientId}/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("clientId", client_id)
            .with_path_param("countryCode", country_code)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrieveUserEligibilitiesIndirectResponse.from_dict)


class AdminEligibilitiesResource:
    """Admin eligibilities endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_on_behalf(
        self,
        *,
        user_id: str,
        client_id: str,
        country_code: str,
        publisher_user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[RetrieveUserEligibilitiesIndirectResponse]:
        """Checks a user's legal eligibility against active policies

        Retrieves active policies and their conformance status for a user. The service supports cross-namespace checking between the game namespace and publisher namespace: if an active policy also exists in the publisher namespace, the service checks conformance there.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId}:LEGAL [READ]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            publisher_user_id: AccelByte user ID of the publisher account, used for publisher legal scenarios.
            client_id: OAuth client ID
            country_code: ISO 3166-1 alpha-2 country code to scope the eligibility check.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/agreement/admin/namespaces/{namespace}/users/{userId}/eligibilities"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if publisher_user_id is not None:
            builder = builder.with_query_param("publisherUserId", publisher_user_id)
        builder = builder.with_query_param("clientId", client_id)
        builder = builder.with_query_param("countryCode", country_code)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, RetrieveUserEligibilitiesIndirectResponse.from_dict)
