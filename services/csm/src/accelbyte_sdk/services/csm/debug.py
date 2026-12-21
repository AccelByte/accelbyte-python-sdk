# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelAppDebugInfoResponse,
    ApimodelAppItem,
    ApimodelUpdateDebugModeRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminDebugResource:
    """Admin debug endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        app: str,
        namespace: str | None = None,
    ) -> Result[ApimodelAppDebugInfoResponse]:
        """Get debug info for an extend app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [READ]&lt;/code&gt;

        Returns the list of debug-ready pods and exposed services for the given extend app.

        A pod is included only when it is in &lt;code&gt;Running&lt;/code&gt; phase and has an
        &lt;code&gt;extend-proxy-sidecar&lt;/code&gt; container.

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/debuginfo"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppDebugInfoResponse.from_dict)

    async def update(
        self,
        *,
        app: str,
        body: ApimodelUpdateDebugModeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelAppItem]:
        """Enable or disable remote debug mode for an extend app

        Required permission : &lt;code&gt;ADMIN:NAMESPACE:{namespace}:EXTEND:APP [UPDATE]&lt;/code&gt;

        Enable or disable the remote debug sidecar container for the specified extend app.

        When enabled and the app is in &lt;code&gt;deployment-running&lt;/code&gt; status, a new deployment will be
        triggered automatically to apply the debug container configuration.

        This operation is rejected with &lt;code&gt;409 Conflict&lt;/code&gt; if the app is currently in a
        transitional state (app-creating, app-removing, app-stopping).

        Args:
            app: App Name. Expected format: (^[A-Za-z](?:[A-Za-z0-9\\-]*[A-Za-z0-9])?$)
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/csm/v4/admin/namespaces/{namespace}/apps/{app}/debugmode"
            )
            .with_bearer_token()
            .with_path_param("app", app)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelAppItem.from_dict)
