# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .integrations import (
    AdminIntegrationsResource,
)
from .inventories import (
    AdminInventoriesResource,
    InventoriesResource,
)
from .inventory_definitions import (
    AdminInventoryDefinitionsResource,
    InventoryDefinitionsResource,
)
from .item_types import (
    AdminItemTypesResource,
    ItemTypesResource,
)
from .items import (
    AdminItemsResource,
    ItemsResource,
)
from .tags import (
    AdminTagsResource,
    TagsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class InventoryAdmin:
    """Admin INVENTORY endpoints, reached through ``inventory.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def integrations(self) -> AdminIntegrationsResource:
        return AdminIntegrationsResource(self._sdk)

    @cached_property
    def inventories(self) -> AdminInventoriesResource:
        return AdminInventoriesResource(self._sdk)

    @cached_property
    def inventory_definitions(self) -> AdminInventoryDefinitionsResource:
        return AdminInventoryDefinitionsResource(self._sdk)

    @cached_property
    def item_types(self) -> AdminItemTypesResource:
        return AdminItemTypesResource(self._sdk)

    @cached_property
    def items(self) -> AdminItemsResource:
        return AdminItemsResource(self._sdk)

    @cached_property
    def tags(self) -> AdminTagsResource:
        return AdminTagsResource(self._sdk)


class Inventory:
    """INVENTORY service. Create one with ``Inventory(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> InventoryAdmin:
        return InventoryAdmin(self._sdk)

    @cached_property
    def inventories(self) -> InventoriesResource:
        return InventoriesResource(self._sdk)

    @cached_property
    def inventory_definitions(self) -> InventoryDefinitionsResource:
        return InventoryDefinitionsResource(self._sdk)

    @cached_property
    def item_types(self) -> ItemTypesResource:
        return ItemTypesResource(self._sdk)

    @cached_property
    def items(self) -> ItemsResource:
        return ItemsResource(self._sdk)

    @cached_property
    def tags(self) -> TagsResource:
        return TagsResource(self._sdk)


__all__ = ["Inventory", "InventoryAdmin"]
