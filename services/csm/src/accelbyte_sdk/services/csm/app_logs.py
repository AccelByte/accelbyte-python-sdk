# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelGetAppLogExportResponse,
    ApimodelListAppLogExportResponse,
    ApimodelStartAppLogExportRequest,
    ApimodelStartAppLogExportResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminAppLogsResource:
    """Admin app-logs endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_live_stream(
        self,
        *,
        app: str,
        follow: bool | None = None,
        pods: int | None = None,
        previous: bool | None = None,
        since_seconds: int | None = None,
        tail_lines: int | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Stream live logs from an extend app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Streams logs from the extend app pods over Server-Sent Events (SSE).
        By default only the &lt;code&gt;service&lt;/code&gt; container is streamed.

        Individual log lines larger than 256KiB are not streamed; that pod source
        ends with a pod-done error for the oversized line.

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
            follow: Stream continuously
            pods: Number of newest running replicas to stream (default: 1; max from CSM_LOG_STREAM_MAX_PODS_PER_REQUEST; soft-capped to available Running pods)
            previous: Previously terminated containers
            since_seconds: Logs newer than N seconds
            tail_lines: Lines per container before following
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/logs"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if follow is not None:
            builder = builder.with_query_param("follow", follow)
        if pods is not None:
            builder = builder.with_query_param("pods", pods)
        if previous is not None:
            builder = builder.with_query_param("previous", previous)
        if since_seconds is not None:
            builder = builder.with_query_param("sinceSeconds", since_seconds)
        if tail_lines is not None:
            builder = builder.with_query_param("tailLines", tail_lines)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def start_export(
        self,
        *,
        app: str,
        body: ApimodelStartAppLogExportRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelStartAppLogExportResponse]:
        """Start an async historical log export

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [CREATE]&lt;/code&gt;

        Starts an asynchronous export of the app&#39;s logs for the requested
        time range. The response is immediate (202 Accepted) with an
        &lt;code&gt;exportId&lt;/code&gt; the caller polls via
        &lt;code&gt;GET /logs/export/{exportId}&lt;/code&gt;.

        The time range must be RFC3339 UTC with a trailing &lt;code&gt;Z&lt;/code&gt;,
        must satisfy &lt;code&gt;endTime &amp;gt; startTime&lt;/code&gt;, cannot start in
        the future, and cannot exceed the configured max range (default
        7 days). An &lt;code&gt;endTime&lt;/code&gt; after now is clamped to now.
        Included lines are those whose &lt;code&gt;timeUnixNano&lt;/code&gt; is in
        the half-open interval &lt;code&gt;[startTime, endTime)&lt;/code&gt; from
        the app&#39;s &lt;code&gt;service&lt;/code&gt; container only (same scope as
        live stream; sidecar and init containers are not exported).
        Glue &lt;code&gt;datehour&lt;/code&gt; is only a partition prune. Quotas:
        &lt;ul&gt;
        &lt;li&gt;Per-user quota per UTC day (default: 10)&lt;/li&gt;
        &lt;li&gt;Concurrent preparing exports per namespace (default: 3)&lt;/li&gt;
        &lt;/ul&gt;

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/logs/export"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelStartAppLogExportResponse.from_dict)

    async def get_export(
        self,
        *,
        app: str,
        export_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelGetAppLogExportResponse]:
        """Get one historical log export

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Returns the current status of an export job. On &lt;code&gt;ready&lt;/code&gt;
        and within the retention window, the response includes a
        presigned &lt;code&gt;downloadUrl&lt;/code&gt;. On &lt;code&gt;failed&lt;/code&gt;, a
        short &lt;code&gt;message&lt;/code&gt; is included. There is no
        &lt;code&gt;expired&lt;/code&gt; status; compare &lt;code&gt;expiresAt&lt;/code&gt; to
        the current time. Poll until &lt;code&gt;status&lt;/code&gt; is
        &lt;code&gt;ready&lt;/code&gt; or &lt;code&gt;failed&lt;/code&gt;.

        &lt;code&gt;downloadUrl&lt;/code&gt; is short-lived (default 15 minutes) and is
        issued once. The first successful call sets &lt;code&gt;downloadedAt&lt;/code&gt;.
        Later calls omit &lt;code&gt;downloadUrl&lt;/code&gt;. &lt;code&gt;expiresAt&lt;/code&gt;
        is how long the export stays downloadable before that first call
        (default 24 hours from the POST), not the lifetime of the URL.

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            export_id: Export job id returned by the POST endpoint
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/logs/export/{exportId}"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("exportId", export_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelGetAppLogExportResponse.from_dict)

    async def list_exports(
        self,
        *,
        app: str,
        limit: int | None = None,
        offset: int | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelListAppLogExportResponse]:
        """List historical log exports for an app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Returns one page of export jobs for the app, newest first.
        Default page size is 5 (&lt;code&gt;?limit=5&amp;amp;offset=0&lt;/code&gt;);
        the hard cap is 20. The &lt;code&gt;paging&lt;/code&gt; object uses the
        same first/last/next/previous shape as other CSM lists.
        The response does not include a &lt;code&gt;downloadUrl&lt;/code&gt;.

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
            limit: Page size. Default 5, max 20.
            offset: Number of rows to skip. Default 0.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/logs/exports"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelListAppLogExportResponse.from_dict)
