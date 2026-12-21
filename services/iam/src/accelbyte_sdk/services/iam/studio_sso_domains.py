# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    AccountcommonStudioSSODomainResponse,
    AccountcommonStudioSSODomainsResponse,
    ModelStudioSSODomainCreateRequest,
    ModelStudioSSODomainUpdateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminStudioSsoDomainsResource:
    """Admin studio-sso-domains endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioSSODomainsResponse]:
        """Lists studio SSO settings

        Lists the SSO settings of the studio&#39;s verified domains. Only available in multi-tenant mode, for a Studio Admin of the studio, a Super Admin or an AccelByte View Only admin.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [READ]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/sso/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioSSODomainsResponse.from_dict)

    async def create(
        self,
        *,
        body: ModelStudioSSODomainCreateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioSSODomainResponse]:
        """Creates a studio SSO setting

        Sets up Admin Portal SSO for a verified domain of the studio and a platform. A person who signs in with that platform and an account on the domain joins the studio with the default role. Only available in multi-tenant mode, for a Studio Admin of the studio or a Super Admin.

        The default role is Studio Admin, Game Admin, View Only or none. Its namespaces are the studio namespace, {studio}- or game namespaces of the studio, and the caller must be allowed to assign the role in each of them.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [CREATE]

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/sso/domains"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioSSODomainResponse.from_dict)

    async def delete(
        self,
        *,
        domain: str,
        platform_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a studio SSO setting

        Turns off SSO for the domain and platform. People who already joined the studio keep their accounts and roles.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [DELETE]

        Args:
            domain: Domain, e.g. example.com. An internationalized domain is in punycode form.
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            platform_id: Platform ID of the SSO setting.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/sso/domains/{domain}/platforms/{platformId}"
            )
            .with_bearer_token()
            .with_path_param("domain", domain)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        domain: str,
        platform_id: str,
        body: ModelStudioSSODomainUpdateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[AccountcommonStudioSSODomainResponse]:
        """Updates a studio SSO setting

        Changes the default role of an SSO setting. The role rules are the same as when creating the setting. People who already joined the studio keep their roles.

        Required permission: ADMIN:NAMESPACE:{namespace}:DOMAIN [UPDATE]

        Args:
            domain: Domain, e.g. example.com. An internationalized domain is in punycode form.
            namespace: Accepts alphanumeric, with hyphens allowed between segments
            platform_id: Platform ID of the SSO setting.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/iam/v3/admin/namespaces/{namespace}/sso/domains/{domain}/platforms/{platformId}"
            )
            .with_bearer_token()
            .with_path_param("domain", domain)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, AccountcommonStudioSSODomainResponse.from_dict)
