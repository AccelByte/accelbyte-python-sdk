# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    FulfillmentScriptCreate,
    FulfillmentScriptInfo,
    FulfillmentScriptUpdate,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminFulfillmentScriptResource:
    """Admin fulfillment-script endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def list(self) -> Result[list[FulfillmentScriptInfo]]:
        """Lists all fulfillment scripts

        [Not supported yet in AGS Shared Cloud] List all fulfillment scripts.

        Required permission: ADMIN:FULFILLMENT [READ]
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/platform/admin/fulfillment/scripts")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, lambda d: [FulfillmentScriptInfo.from_dict(x) for x in d]
        )

    async def get(
        self,
        *,
        id_: str,
    ) -> Result[FulfillmentScriptInfo]:
        """Retrieves a fulfillment script by ID

        [Not supported yet in AGS Shared Cloud] Get fulfillment script by id. Other detail info: Returns: get fulfillment script

        Required permission: ADMIN:FULFILLMENT [READ]

        Args:
            id_: Fulfillment script ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url() + "/platform/admin/fulfillment/scripts/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentScriptInfo.from_dict)

    async def create(
        self,
        *,
        id_: str,
        body: FulfillmentScriptCreate | dict[str, Any] | None = None,
    ) -> Result[FulfillmentScriptInfo]:
        """Creates a fulfillment script

        [Not supported yet in AGS Shared Cloud] Create fulfillment script. Other detail info: Fulfillment scripts add custom fulfillment logic based on ITEM_TYPE: [MEDIA,INGAMEITEM] for now, and the custom scripts only cover `grantDays`. Example for `grantDays`: `order && ((order.currency && order.currency.currencyCode) == 'LP' || order.isFree) ? 30 : -1`

        Required permission: ADMIN:FULFILLMENT [CREATE]

        Args:
            id_: Fulfillment script ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url() + "/platform/admin/fulfillment/scripts/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentScriptInfo.from_dict)

    async def delete(
        self,
        *,
        id_: str,
    ) -> Result[None]:
        """Deletes a fulfillment script

        [Not supported yet in AGS Shared Cloud] Delete fulfillment script.

        Required permission: ADMIN:FULFILLMENT [DELETE]

        Args:
            id_: Fulfillment script ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url() + "/platform/admin/fulfillment/scripts/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        id_: str,
        body: FulfillmentScriptUpdate | dict[str, Any] | None = None,
    ) -> Result[FulfillmentScriptInfo]:
        """Updates a fulfillment script

        [Not supported yet in AGS Shared Cloud] Update fulfillment script.

        Required permission: ADMIN:FULFILLMENT [UPDATE]

        Args:
            id_: Fulfillment script ID.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url() + "/platform/admin/fulfillment/scripts/{id}"
            )
            .with_bearer_token()
            .with_path_param("id", id_)
            .with_json_body(to_json(body) if body is not None else {})
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, FulfillmentScriptInfo.from_dict)
