# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .image_model import Image
from .inventoryconfig_model import InventoryConfig
from .lootboxconfig_model import LootBoxConfig
from .optionboxconfig_model import OptionBoxConfig
from .purchasecondition_model import PurchaseCondition
from .recurring_model import Recurring
from .saleconfig_model import SaleConfig


@dataclass(kw_only=True)
class FullItemInfo:
    """Complete catalog item information including pricing, entitlement, localization, and configuration details."""

    app_id: str | None = None
    """App id, required when itemType is APP"""
    app_type: str | None = None
    """App type, required when itemType is APP"""
    base_app_id: str | None = None
    """Unique identifier for the base application this item belongs to."""
    booth_name: str | None = None
    """Booth name to get tickets while it's item type is CODE"""
    bound_item_ids: list[str] | None = None
    """IDs of the items this item is bound to."""
    category_path: str | None = None
    """Category path this item belongs to in the store hierarchy."""
    clazz: str | None = None
    """Customized item clazz"""
    created_at: str
    """Timestamp when the item was created. Format: ISO 8601 (RFC 3339)."""
    display_order: int | None = None
    """Sort order of the item in store listings."""
    entitlement_type: str
    """Type of entitlement the user receives when purchasing the item. Valid values: CONSUMABLE, DURABLE."""
    ext: dict[str, Any] | None = None
    """Customized item properties"""
    features: list[str] | None = None
    """List of feature flags associated with the item."""
    flexible: bool | None = None
    """Whether it supported flexible pricing"""
    images: list[Image] | None = None
    """List of images associated with the item."""
    inventory_config: InventoryConfig | None = None
    """Inventory configuration defining limits and tracking behavior for this item."""
    item_id: str
    """Unique identifier for the catalog item."""
    item_ids: list[str] | None = None
    """Bundle item's item ids"""
    item_qty: dict[str, int] | None = None
    """ItemQty, the quantity of item in itemIds, default 1, should be empty if item type is not 'BUNDLE'"""
    item_type: str
    """Type of catalog item. Valid values: APP, BUNDLE, CODE, COINS, EXTENSION, INGAMEITEM, LOOTBOX, MEDIA, OPTIONBOX, SEASON, SUBSCRIPTION."""
    listable: bool | None = None
    """Whether can be visible in Store for public user"""
    localizations: dict[str, Any]
    """Localized item metadata keyed by language tag."""
    loot_box_config: LootBoxConfig | None = None
    """Loot box configuration for this item."""
    max_count: int | None = None
    """Max count, -1 means UNLIMITED, unset when itemType is CODE"""
    max_count_per_user: int | None = None
    """Max count per user, -1 means UNLIMITED"""
    name: str
    """Display name of the item."""
    namespace: str
    """Game namespace"""
    option_box_config: OptionBoxConfig | None = None
    """Option box configuration for this item."""
    purchasable: bool | None = None
    """Whether the item is available for purchase."""
    purchase_condition: PurchaseCondition | None = None
    """Conditions that must be met before a user can purchase the item."""
    recurring: Recurring | None = None
    """Recurrence settings for subscription items."""
    region_data: dict[str, Any]
    """Pricing and availability data by region."""
    sale_config: SaleConfig | None = None
    """Sale configuration for discounted pricing."""
    season_type: str | None = None
    """Season type, required while itemType is SEASON"""
    section_exclusive: bool | None = None
    """Whether the item is available for purchase only through store sections."""
    sellable: bool | None = None
    """Whether the user can sell this item back."""
    sku: str | None = None
    """Stock-keeping unit identifier for the item."""
    stackable: bool | None = None
    """Whether stack the CONSUMABLE entitlement"""
    status: str
    """Publication status of the item. Valid values: ACTIVE, INACTIVE."""
    tags: list[str] | None = None
    """List of tags associated with the item."""
    target_currency_code: str | None = None
    """The target currency code of coin Item"""
    target_item_id: str | None = None
    """[Going to deprecate]Target item id if this item is mapping from game namespace"""
    target_namespace: str | None = None
    """The target namespace of a cross namespace item"""
    thumbnail_url: str | None = None
    """URL of the item's thumbnail image."""
    updated_at: str
    """Timestamp when the item was last updated. Format: ISO 8601 (RFC 3339)."""
    use_count: int | None = None
    """Item use count, required when entitlement type is consumable or itemType is COINS"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "FullItemInfo":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            base_app_id=d.get("baseAppId"),
            booth_name=d.get("boothName"),
            bound_item_ids=d.get("boundItemIds", []),
            category_path=d.get("categoryPath"),
            clazz=d.get("clazz"),
            created_at=d.get("createdAt"),
            display_order=d.get("displayOrder"),
            entitlement_type=d.get("entitlementType"),
            ext=d.get("ext"),
            features=d.get("features", []),
            flexible=d.get("flexible"),
            images=[Image.from_dict(x) for x in d.get("images") or []],
            inventory_config=InventoryConfig.from_dict(d["inventoryConfig"])
            if d.get("inventoryConfig")
            else None,
            item_id=d.get("itemId"),
            item_ids=d.get("itemIds", []),
            item_qty=d.get("itemQty"),
            item_type=d.get("itemType"),
            listable=d.get("listable"),
            localizations=d.get("localizations"),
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
            region_data=d.get("regionData"),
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
        if self.listable is not None:
            out["listable"] = self.listable
        if self.localizations is not None:
            out["localizations"] = self.localizations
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
        if self.region_data is not None:
            out["regionData"] = self.region_data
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
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
