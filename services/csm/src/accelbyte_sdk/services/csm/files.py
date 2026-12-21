# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminFilesResource:
    """Admin files endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get(
        self,
        *,
        file_path: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Retrieves a hosted static file

        Serves static files used by Extend features, such as App UI files. Files are served with immutable caching headers.

        Required permission: ADMIN:NAMESPACE:{namespace}:EXTEND:FILES [READ]

        Args:
            file_path: Path to file under namespace assets
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/csm/v1/admin/namespaces/{namespace}/files/{filePath}"
            )
            .with_bearer_token()
            .with_path_param("filePath", file_path)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
