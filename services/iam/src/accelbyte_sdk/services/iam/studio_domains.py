# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonStudioDomainResponse,
    AccountcommonStudioDomainsResponse,
    ModelStudioDomainCreateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminStudioDomainsResource:
    """Admin studio-domains endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        domain: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        studio_namespace: str | None = None,
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioDomainsResponse]:
        """Lists studio domains

        Lists the domains of the studio with their SSO settings. The code and TXT record are only returned while a domain is pending and its code has not expired.

        On the publisher namespace, the domains of all studios are returned, never with the codes.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [READ]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            domain: Part of the domain to filter by.
            limit: Number of results to return.
            offset: Number of results to skip.
            status: Status to filter by.
            studio_namespace: Studio namespace to filter by. Publisher namespace only.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if domain is not None:
            builder = builder.with_query_param("domain", domain)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if studio_namespace is not None:
            builder = builder.with_query_param("studioNamespace", studio_namespace)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioDomainsResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelStudioDomainCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioDomainResponse]:
        """Adds a studio domain

        Claims a domain for the studio and returns the DNS TXT record that proves the studio owns it. Only available in multi-tenant mode.

        Adding a domain the studio already claims returns the pending claim, or a new code when the old one expired. A domain verified by any studio cannot be added.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [CREATE]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioDomainResponse.from_dict)

    async def delete(
        self,
        *,
        domain: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a studio domain

        Cancels a pending domain or releases a verified one. The SSO settings of the domain are deleted with it.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [DELETE]

        Args:
            domain: Domain, e.g. example.com. An internationalized domain is in punycode form.
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/domains/{domain}"
            )
            .with_bearer_token()
            .with_path_param("domain", domain)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def verify(
        self,
        *,
        domain: str,
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioDomainResponse]:
        """Verifies a studio domain

        Looks up the DNS TXT record of a pending domain now, instead of waiting for the periodic check. A studio can verify a domain once every 30 seconds.

        When the record is not found yet, the domain stays pending and the response says so; DNS propagation can take up to 72 hours. An expired domain must be added again.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [UPDATE]

        Args:
            domain: Domain, e.g. example.com. An internationalized domain is in punycode form.
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/domains/{domain}/verify"
            )
            .with_bearer_token()
            .with_path_param("domain", domain)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioDomainResponse.from_dict)
