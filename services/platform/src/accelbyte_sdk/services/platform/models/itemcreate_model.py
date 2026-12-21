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
from .recurring_model import Recurring
from .saleconfig_model import SaleConfig


@dataclass(kw_only=True)
class ItemCreate:
    """A DTO object for creating item API call."""

    app_id: str | None = None
    """AppId, required if appType is present, alpha numeric, max length is 255"""
    app_type: str | None = None
    """Application type for APP items (e.g. GAME, SOFTWARE, DLC, DEMO)."""
    base_app_id: str | None = None
    """App ID of the parent game to link this item to."""
    booth_name: str | None = None
    """Booth name to get tickets while ItemType is CODE, Campaign or KeyGroup should located in targetNamespace if targetNamespace not null"""
    category_path: str
    """Category Path, A path separated by '/', will not show in store if it set to blank, max length is 255"""
    clazz: str | None = None
    """Customized item clazz"""
    display_order: int | None = None
    """Sort order for this item within its category. Lower values appear first."""
    entitlement_type: str
    """Entitlement type the user receives when purchasing this item."""
    ext: dict[str, Any] | None = None
    """Customized item properties"""
    features: list[str] | None = None
    """Features, allowed characters from a-zA-Z0-9_:- and start/end in alphanumeric with length range from 1 to 127"""
    flexible: bool | None = None
    """Whether flexible pricing applied, only applied if itemType is BUNDLE"""
    images: list[Image] | None = None
    """Image assets associated with this item."""
    inventory_config: InventoryConfig | None = None
    """Inventory configuration for this item, including slot usage and custom attribute schemas."""
    item_id: str | None = None
    """Item ID (optional). UUID V4 without hyphen format"""
    item_ids: list[str] | None = None
    """ItemIds, should be empty if item type is not 'BUNDLE'"""
    item_qty: dict[str, int] | None = None
    """ItemQty, the quantity of item in itemIds, default 1, should be empty if item type is not 'BUNDLE'"""
    item_type: str
    """Type of store item (e.g. APP, COINS, INGAMEITEM, BUNDLE, CODE, SUBSCRIPTION)."""
    listable: bool | None = None
    """Whether can be visible in Store for public user"""
    localizations: dict[str, Any]
    """Localization, key language, value localization content"""
    loot_box_config: LootBoxConfig | None = None
    """Loot box configuration. Required when item type is LOOTBOX; must be omitted otherwise."""
    max_count: int | None = None
    """Max count, -1 means UNLIMITED, unset when itemType is CODE"""
    max_count_per_user: int | None = None
    """Max count per user, -1 means UNLIMITED"""
    name: str
    """Name, max length is 127"""
    option_box_config: OptionBoxConfig | None = None
    """Option box config, should be empty if item type is not 'OPTIONBOX'"""
    purchasable: bool | None = None
    """Whether users can purchase this item in the store."""
    recurring: Recurring | None = None
    """Recurring billing configuration for subscription items."""
    region_data: dict[str, Any]
    """Region data map, key is region, value is region data list"""
    sale_config: SaleConfig | None = None
    """Sale configuration. Required when sellable is true."""
    season_type: str | None = None
    """Season pass type for season-related items (e.g. PASS, TIER)."""
    section_exclusive: bool | None = None
    """Whether this item is only available through store sections."""
    sellable: bool | None = None
    """Sellable, whether allow to sell back to store"""
    sku: str | None = None
    """Sku, allowed characters from a-zA-Z0-9_:- and start/end in alphanumeric, max length is 127"""
    stackable: bool | None = None
    """Whether to stack the entitlement when entitlement type is 'CONSUMABLE'"""
    status: str
    """Publication status of this item. Valid values: ACTIVE, INACTIVE."""
    tags: list[str] | None = None
    """Tags, allowed characters from a-zA-Z0-9:_- with length range from 1 to 30, should start and end in upper/lowercase/number, an item has max 20 tags."""
    target_currency_code: str | None = None
    """Target currency code, required if item type is 'COINS'"""
    target_namespace: str | None = None
    """Target namespace, require when sell a game's item on the publisher namespace"""
    thumbnail_url: str | None = None
    """URL of the thumbnail image for this item."""
    use_count: int | None = None
    """Represent entitlement count when entitlement type is 'CONSUMABLE', and represent coin count when itemType is 'COINS'"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ItemCreate":
        return cls(
            app_id=d.get("appId"),
            app_type=d.get("appType"),
            base_app_id=d.get("baseAppId"),
            booth_name=d.get("boothName"),
            category_path=d.get("categoryPath"),
            clazz=d.get("clazz"),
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
            option_box_config=OptionBoxConfig.from_dict(d["optionBoxConfig"])
            if d.get("optionBoxConfig")
            else None,
            purchasable=d.get("purchasable"),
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
            target_namespace=d.get("targetNamespace"),
            thumbnail_url=d.get("thumbnailUrl"),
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
        if self.category_path is not None:
            out["categoryPath"] = self.category_path
        if self.clazz is not None:
            out["clazz"] = self.clazz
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
        if self.option_box_config is not None:
            out["optionBoxConfig"] = self.option_box_config.to_dict()
        if self.purchasable is not None:
            out["purchasable"] = self.purchasable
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
        if self.target_namespace is not None:
            out["targetNamespace"] = self.target_namespace
        if self.thumbnail_url is not None:
            out["thumbnailUrl"] = self.thumbnail_url
        if self.use_count is not None:
            out["useCount"] = self.use_count
        return out
