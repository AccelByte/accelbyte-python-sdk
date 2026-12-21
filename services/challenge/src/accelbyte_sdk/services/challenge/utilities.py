# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ModelItemReferenceResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminUtilitiesResource:
    """Admin utilities endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list_item_references(
        self,
        *,
        item_id: str,
        namespace: str | None = None,
    ) -> Result[ModelItemReferenceResponse]:
        """Retrieves challenge references for an ecommerce item

        Retrieves challenges that reference a specific ecommerce item by its item ID.

        Required permission: ADMIN:NAMESPACE:{namespace}:CHALLENGE [READ]

        Args:
            namespace: Game namespace
            item_id: The id of the ecommerce item
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/challenge/v1/admin/namespaces/{namespace}/challenges/item/references"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        builder = builder.with_query_param("itemId", item_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelItemReferenceResponse.from_dict)
