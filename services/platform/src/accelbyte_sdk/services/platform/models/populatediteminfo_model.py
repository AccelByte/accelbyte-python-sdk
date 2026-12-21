# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image
from .inventoryconfig_model import InventoryConfig
from .bundlediteminfo_model import BundledItemInfo
from .lootboxconfig_model import LootBoxConfig
from .optionboxconfig_model import OptionBoxConfig
from .purchasecondition_model import PurchaseCondition
from .recurring_model import Recurring
from .regiondataitem_model import RegionDataItem
from .saleconfig_model import SaleConfig


@dataclass(kw_only=True)
class PopulatedItemInfo:
    """Item record populated with localized content, region pricing, and configuration for display."""

    app_id: str | None = None
    """App id, required when itemType is APP"""
    app_type: str | None = None
    """App type, required when itemType is APP"""
    base_app_id: str | None = None
    """Unique identifier of the base application this item belongs to."""
    booth_name: str | None = None
    """Booth name to get tickets while it's item type is CODE"""
    bound_item_ids: list[str] | None = None
    """IDs of items this item is bound to."""
    category_path: str
    """Category path for this item in the store hierarchy."""
    clazz: str | None = None
    """Customized item clazz"""
    created_at: str
    """Timestamp when the item was created. Format: ISO 8601 (RFC 3339)."""
    description: str | None = None
    """description info"""
    display_order: int | None = None
    """Sort order for displaying this item in listings."""
    entitlement_type: str
    """Type of entitlement the user receives when purchasing this item."""
    ext: dict[str, Any] | None = None
    """Customized item properties"""
    features: list[str] | None = None
    """List of feature tags associated with this item."""
    flexible: bool | None = None
    """Whether flexible pricing applied, only applied if itemType is BUNDLE"""
    fresh: bool | None = None
    """Whether this item record is freshly retrieved from the source."""
    images: list[Image] | None = None
    """List of images associated with this item."""
    inventory_config: InventoryConfig | None = None
    """Inventory configuration for this item."""
    item_id: str
    """Unique identifier for this item."""
    item_ids: list[str] | None = None
    """ItemIds, should be empty if item type is not 'BUNDLE'"""
    item_qty: dict[str, int] | None = None
    """ItemQty, the quantity of item in itemIds, default 1, should be empty if item type is not 'BUNDLE'"""
    item_type: str
    """Type of this item."""
    items: list[BundledItemInfo] | None = None
    """Bundle items, populated only when the item type is BUNDLE or OPTIONBOX."""
    language: str
    """Language tag for the localized content."""
    listable: bool | None = None
    """Whether can be visible in Store for public user"""
    local_ext: dict[str, Any] | None = None
    """Localization-specific extended properties."""
    long_description: str | None = None
    """Long-form description of the item."""
    loot_box_config: LootBoxConfig | None = None
    """Loot box configuration for this item."""
    max_count: int | None = None
    """Max count, -1 means UNLIMITED, unset when itemType is CODE"""
    max_count_per_user: int | None = None
    """Max count per user, -1 means UNLIMITED"""
    name: str
    """Display name of this item."""
    namespace: str
    """Game namespace."""
    option_box_config: OptionBoxConfig | None = None
    """Option box configuration for this item."""
    purchasable: bool | None = None
    """Whether the user can purchase this item."""
    purchase_condition: PurchaseCondition | None = None
    """Purchase condition that must be met before buying this item."""
    recurring: Recurring | None = None
    """Recurring subscription configuration for this item."""
    region: str
    """Region for which this item has localized content."""
    region_data: list[RegionDataItem] | None = None
    """Region-specific pricing and availability data."""
    sale_config: SaleConfig | None = None
    """Sale configuration for this item."""
    season_type: str | None = None
    """Season type, required while itemType is SEASON"""
    section_exclusive: bool | None = None
    """Whether this item is only available within a store section."""
    sellable: bool | None = None
    """Whether allow to sell back to store"""
    sku: str | None = None
    """Unique SKU for this item."""
    stackable: bool | None = None
    """Whether stack the CONSUMABLE entitlement"""
    status: str
    """Current status of this item."""
    tags: list[str] | None = None
    """List of tags associated with this item."""
    target_currency_code: str | None = None
    """Target currency code of coin item"""
    target_item_id: str | None = None
    """[Going to deprecate]Target item id if this item is mapping from game namespace."""
    target_namespace: str | None = None
    """The target namespace of a cross namespace item"""
    thumbnail_url: str | None = None
    """URL of the item's thumbnail image."""
    title: str
    """Display name of the item, shown in the storefront."""
    updated_at: str
    """Timestamp when the item was last updated. Format: ISO 8601 (RFC 3339)."""
    use_count: int | None = None
    """Item use count, required when entitlement type is consumable or itemType is COINS"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "PopulatedItemInfo":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            base_app_id=d.get("baseAppId"),
            booth_name=d.get("boothName"),
            bound_item_ids=d.get("boundItemIds", []),
            category_path=d.get("categoryPath"),
            clazz=d.get("clazz"),
            created_at=d.get("createdAt"),
            description=d.get("description"),
            display_order=d.get("displayOrder"),
            entitlement_type=d.get("entitlementType"),
            ext=d.get("ext"),
            features=d.get("features", []),
            flexible=d.get("flexible"),
            fresh=d.get("fresh"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            inventory_config=InventoryConfig.from_dict(d["inventoryConfig"])
            if d.get("inventoryConfig")
            else None,
            item_id=d.get("itemId"),
            item_ids=d.get("itemIds", []),
            item_qty=d.get("itemQty"),
            item_type=d.get("itemType"),
            items=[BundledItemInfo.from_dict(x) for x in d.get("items") or []],
            language=d.get("language"),
            listable=d.get("listable"),
            local_ext=d.get("localExt"),
            long_description=d.get("longDescription"),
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
            purchase_condition=PurchaseCondition.from_dict(d["purchaseCondition"])
            if d.get("purchaseCondition")
            else None,
            recurring=Recurring.from_dict(d["recurring"])
            if d.get("recurring")
            else None,
            region=d.get("region"),
            region_data=[
                RegionDataItem.from_dict(x) for x in d.get("regionData") or []
            ],
            sale_config=SaleConfig.from_dict(d["saleConfig"])
            if d.get("saleConfig")
            else None,
            season_type=d.get("seasonType"),
            section_exclusive=d.get("sectionExclusive"),
            sellable=d.get("sellable"),
            sku=d.get("sku"),
            stackable=d.get("stackable"),
            status=d.get("status"),
            tags=d.get("tags", []),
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
        if self.bound_item_ids is not None:
            out["boundItemIds"] = self.bound_item_ids
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.clazz is not None:
            out["clazz"] = self.clazz
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.description is not None:
            out["description"] = self.description
        if self.display_order is not None:
            out["displayOrder"] = self.display_order
        if self.entitlement_type is not None:
            out["entitlementType"] = self.entitlement_type
        if self.ext is not None:
            out["ext"] = self.ext
        if self.features is not None:
            out["features"] = self.features
        if self.flexible is not None:
            out["flexible"] = self.flexible
        if self.fresh is not None:
            out["fresh"] = self.fresh
        if self.images is not None:
            out["images"] = [x.to_dict() for x in self.images]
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
        if self.items is not None:
            out["items"] = [x.to_dict() for x in self.items]
        if self.language is not None:
            out["language"] = self.language
        if self.listable is not None:
            out["listable"] = self.listable
        if self.local_ext is not None:
            out["localExt"] = self.local_ext
        if self.long_description is not None:
            out["longDescription"] = self.long_description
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
        if self.purchase_condition is not None:
            out["purchaseCondition"] = self.purchase_condition.to_dict()
        if self.recurring is not None:
            out["recurring"] = self.recurring.to_dict()
        if self.region is not None:
            out["region"] = self.region
        if self.region_data is not None:
            out["regionData"] = [x.to_dict() for x in self.region_data]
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
        if self.status is not None:
            out["status"] = self.status
        if self.tags is not None:
            out["tags"] = self.tags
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
