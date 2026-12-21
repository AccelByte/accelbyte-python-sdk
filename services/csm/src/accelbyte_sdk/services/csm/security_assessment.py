# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelCreatePentestRequestBody,
    ApimodelPentestingListResponse,
    ApimodelReportResponse,
    DomainEndpointInfoResult,
    DomainEngagement,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminSecurityAssessmentResource:
    """Admin security-assessment endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ApimodelPentestingListResponse]:
        """Lists security assessment requests for Extend apps in a game namespace

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECURITYASSESSMENT [READ]&lt;/code&gt;

        Lists security assessment requests submitted for Extend Apps in this game namespace. This is a live
        proxy over ASA&#39;s engagement list -- status and findings always reflect ASA&#39;s current state.

        Args:
            namespace: Game Namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/pentestings"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelPentestingListResponse.from_dict)

    async def create(
        self,
        *,
        body: ApimodelCreatePentestRequestBody | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[DomainEngagement]:
        """Creates a new security assessment request for an Extend app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECURITYASSESSMENT [CREATE]&lt;/code&gt;

        Requests a security assessment engagement for an existing, running Extend App. CSM prepares
        dedicated IAM test credentials and submits the engagement to ASA (AGS Security Agent)
        synchronously; only one active engagement per app is allowed at a time.

        Rejected with &lt;code&gt;409 Conflict&lt;/code&gt; when another security assessment session is already active
        for this app. Rejected with &lt;code&gt;400 Bad Request&lt;/code&gt; when the app is not running, a
        submitted endpoint is not present in the app&#39;s OpenAPI spec, or a submitted/discovered
        endpoint permission is invalid.

        Args:
            namespace: Game Namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/pentestings"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DomainEngagement.from_dict)

    async def get_app_endpoints(
        self,
        *,
        app_name: str,
        namespace: str | None = None,
    ) -> Result[DomainEndpointInfoResult]:
        """Gets the testable endpoints and required permissions for a Service Extension app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Returns the endpoint list of a Service Extension app&#39;s exposed API, with each endpoint&#39;s required
        permission auto-discovered from the app&#39;s OpenAPI spec (x-required-permission) or, as a fallback,
        gRPC server reflection. Used to populate the security assessment request form.

        Rejected with &lt;code&gt;404 Not Found&lt;/code&gt; when the app doesn&#39;t exist in this namespace. When
        the app is not running, or has no reachable OpenAPI spec, discovery is skipped and this
        still returns &lt;code&gt;200 OK&lt;/code&gt;, with isAppRunning/hasAPISpec reflecting that state rather
        than erroring.

        Args:
            app_name: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game Namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/pentestings/apps/{appName}/endpoints"
            )
            .with_bearer_token()
            .with_path_param("appName", app_name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, DomainEndpointInfoResult.from_dict)

    async def get_report(
        self,
        *,
        engagement_id: str,
        format: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelReportResponse]:
        """Downloads a completed security assessment report

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:SECURITYASSESSMENT [READ]&lt;/code&gt;

        Returns a pre-signed URL (1 hour expiry) to download the completed security assessment report, as
        PDF or Markdown depending on the &#34;format&#34; query parameter (&#34;pdf&#34; by default, or &#34;md&#34;).

        Rejected with &lt;code&gt;400 Bad Request&lt;/code&gt; for an unsupported &#34;format&#34; value, and
        &lt;code&gt;404 Not Found&lt;/code&gt; when the engagement doesn&#39;t exist or doesn&#39;t belong to the
        caller&#39;s namespace/studio. The report is only available once the engagement&#39;s status is
        COMPLETED.

        Args:
            engagement_id: Numeric engagement ID, as returned by the create or list endpoints. Expected format: digits only, e.g. '12345'
            namespace: Game Namespace
            format: Report file format: 'pdf' (default) or 'md' for Markdown
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/pentestings/{engagementId}/report"
            )
            .with_bearer_token()
            .with_path_param("engagementId", engagement_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if format is not None:
            builder = builder.with_query_param("format", format)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelReportResponse.from_dict)
