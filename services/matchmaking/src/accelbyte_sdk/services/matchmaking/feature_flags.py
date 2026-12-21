# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelsPlayFeatureFlag,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminFeatureFlagsResource:
    """Admin feature-flags endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[ModelsPlayFeatureFlag]:
        """Retrieves the play feature flag for the namespace

        Returns the matchmaking play feature flag for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:PLAYFEATUREFLAG [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/match2/v1/admin/namespaces/{namespace}/playfeatureflag"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayFeatureFlag.from_dict)

    async def update(
        self,
        *,
        body: ModelsPlayFeatureFlag | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ModelsPlayFeatureFlag]:
        """Creates or updates the play feature flag for the namespace

        Creates or updates the play feature flag configuration for the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:PLAYFEATUREFLAG [UPDATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/match2/v1/admin/namespaces/{namespace}/playfeatureflag"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsPlayFeatureFlag.from_dict)

    async def delete(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the play feature flag for the namespace

        Delete matchmaking Play Feature Flag.
        Deleting the current namespace's custom config only removes it from the database, the system will then use the environment variable defined in the ConfigMap instead.

        Required permission: ADMIN:NAMESPACE:{namespace}:MATCHMAKING:PLAYFEATUREFLAG [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/match2/v1/admin/namespaces/{namespace}/playfeatureflag"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
