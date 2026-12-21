# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .inventoryconfig_model import InventoryConfig
from .lootboxconfig_model import LootBoxConfig
from .optionboxconfig_model import OptionBoxConfig
from .recurring_model import Recurring
from .regiondataitem_model import RegionDataItem
from .saleconfig_model import SaleConfig


@dataclass(kw_only=True)
class ItemSnapshot:
    """Immutable snapshot of a store item at the time of purchase, capturing type, pricing, and entitlement configuration."""

    app_id: str | None = None
    """App id, required when itemType is APP"""
    app_type: str | None = None
    """App type, required when itemType is APP"""
    base_app_id: str | None = None
    """Unique identifier for the base application this item belongs to."""
    booth_name: str | None = None
    """Booth name to get tickets while it's item type is CODE"""
    created_at: str | None = None
    """Timestamp when this item was created. Format: ISO 8601."""
    description: str | None = None
    """description"""
    entitlement_type: str
    """Entitlement type the user received when purchasing this item."""
    features: list[str] | None = None
    """Supported features"""
    flexible: bool | None = None
    """Whether flexible pricing applied, only applied if itemType is BUNDLE"""
    inventory_config: InventoryConfig | None = None
    """Inventory configuration for this item, including slot usage and custom attribute schemas."""
    item_id: str
    """Unique identifier for this store item."""
    item_ids: list[str] | None = None
    """ItemIds, should be empty if item type is not 'BUNDLE'"""
    item_qty: dict[str, int] | None = None
    """ItemQty, the quantity of item in itemIds, default 1, should be empty if item type is not 'BUNDLE'"""
    item_type: str
    """Type of store item (e.g. APP, COINS, INGAMEITEM, BUNDLE, CODE, SUBSCRIPTION)."""
    language: str
    """BCP 47 language tag for the locale of this snapshot's localized fields."""
    listable: bool | None = None
    """Whether can be visible in Store for public user"""
    loot_box_config: LootBoxConfig | None = None
    """Loot box configuration for LOOTBOX items."""
    max_count: int | None = None
    """Max count, -1 means UNLIMITED, unset when itemType is CODE"""
    max_count_per_user: int | None = None
    """Max count per user, -1 means UNLIMITED"""
    name: str
    """Display name of the item."""
    namespace: str
    """Item's namespace"""
    option_box_config: OptionBoxConfig | None = None
    """Option box configuration for OPTIONBOX items."""
    purchasable: bool | None = None
    """Whether this item was purchasable at the time of the snapshot."""
    recurring: Recurring | None = None
    """Recurring billing configuration for subscription items."""
    region: str
    """Store region this item was available in."""
    region_data_item: RegionDataItem | None = None
    """Region-specific pricing and availability data at the time of the snapshot."""
    sale_config: SaleConfig | None = None
    """Sale configuration for discounted pricing at the time of the snapshot."""
    season_type: str | None = None
    """Season type, required while itemType is SEASON"""
    section_exclusive: bool | None = None
    """Whether this item was only available through store sections at the time of purchase."""
    sellable: bool | None = None
    """Whether allow to sell back to store"""
    sku: str | None = None
    """Stock-keeping unit identifier for this item."""
    stackable: bool | None = None
    """Whether stack the CONSUMABLE entitlement"""
    target_currency_code: str | None = None
    """Target currency code of coin item"""
    target_item_id: str | None = None
    """[Going to deprecate]Target item id of mapping from game namespace to publisher namespace"""
    target_namespace: str | None = None
    """The target namespace of a cross namespace item"""
    thumbnail_url: str | None = None
    """URL of the thumbnail image for this item."""
    title: str
    """Localized title of the item."""
    updated_at: str | None = None
    """Timestamp when this item was last updated. Format: ISO 8601."""
    use_count: int | None = None
    """Item use count, required when entitlement type is consumable or itemType is COINS"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemSnapshot":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            base_app_id=d.get("baseAppId"),
            booth_name=d.get("boothName"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            entitlement_type=d.get("entitlementType"),
            features=d.get("features", []),
            flexible=d.get("flexible"),
            inventory_config=InventoryConfig.from_dict(d["inventoryConfig"])
            if d.get("inventoryConfig")
            else None,
            item_id=d.get("itemId"),
            item_ids=d.get("itemIds", []),
            item_qty=d.get("itemQty"),
            item_type=d.get("itemType"),
            language=d.get("language"),
            listable=d.get("listable"),
            loot_box_config=LootBoxConfig.from_dict(d["lootBoxConfig"])
            if d.get("lootBoxConfig")
            else None,
            max_count=d.get("maxCount"),
            max_count_per_user=d.get("maxCountPerUser"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            option_box_config=OptionBoxConfig.from_dict(d["optionBoxConfig"])
            if d.get("optionBoxConfig")
            else None,
            purchasable=d.get("purchasable"),
            recurring=Recurring.from_dict(d["recurring"])
            if d.get("recurring")
            else None,
            region=d.get("region"),
            region_data_item=RegionDataItem.from_dict(d["regionDataItem"])
            if d.get("regionDataItem")
            else None,
            sale_config=SaleConfig.from_dict(d["saleConfig"])
            if d.get("saleConfig")
            else None,
            season_type=d.get("seasonType"),
            section_exclusive=d.get("sectionExclusive"),
            sellable=d.get("sellable"),
            sku=d.get("sku"),
            stackable=d.get("stackable"),
            target_currency_code=d.get("targetCurrencyCode"),
            target_item_id=d.get("targetItemId"),
            target_namespace=d.get("targetNamespace"),
            thumbnail_url=d.get("thumbnailUrl"),
            title=d.get("title"),
            updated_at=d.get("updatedAt"),
            use_count=d.get("useCount"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.app_id is not None:
            out["appId"] = self.app_id
        if self.app_type is not None:
            out["appType"] = self.app_type
        if self.base_app_id is not None:
            out["baseAppId"] = self.base_app_id
        if self.booth_name is not None:
            out["boothName"] = self.booth_name
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.entitlement_type is not None:
            out["entitlementType"] = self.entitlement_type
        if self.features is not None:
            out["features"] = self.features
        if self.flexible is not None:
            out["flexible"] = self.flexible
        if self.inventory_config is not None:
            out["inventoryConfig"] = self.inventory_config.to_dict()
        if self.item_id is not None:
            out["itemId"] = self.item_id
        if self.item_ids is not None:
            out["itemIds"] = self.item_ids
        if self.item_qty is not None:
            out["itemQty"] = self.item_qty
        if self.item_type is not None:
            out["itemType"] = self.item_type
        if self.language is not None:
            out["language"] = self.language
        if self.listable is not None:
            out["listable"] = self.listable
        if self.loot_box_config is not None:
            out["lootBoxConfig"] = self.loot_box_config.to_dict()
        if self.max_count is not None:
            out["maxCount"] = self.max_count
        if self.max_count_per_user is not None:
            out["maxCountPerUser"] = self.max_count_per_user
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.option_box_config is not None:
            out["optionBoxConfig"] = self.option_box_config.to_dict()
        if self.purchasable is not None:
            out["purchasable"] = self.purchasable
        if self.recurring is not None:
            out["recurring"] = self.recurring.to_dict()
        if self.region is not None:
            out["region"] = self.region
        if self.region_data_item is not None:
            out["regionDataItem"] = self.region_data_item.to_dict()
        if self.sale_config is not None:
            out["saleConfig"] = self.sale_config.to_dict()
        if self.season_type is not None:
            out["seasonType"] = self.season_type
        if self.section_exclusive is not None:
            out["sectionExclusive"] = self.section_exclusive
        if self.sellable is not None:
            out["sellable"] = self.sellable
        if self.sku is not None:
            out["sku"] = self.sku
        if self.stackable is not None:
            out["stackable"] = self.stackable
        if self.target_currency_code is not None:
            out["targetCurrencyCode"] = self.target_currency_code
        if self.target_item_id is not None:
            out["targetItemId"] = self.target_item_id
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.thumbnail_url is not None:
            out["thumbnailUrl"] = self.thumbnail_url
        if self.title is not None:
            out["title"] = self.title
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
