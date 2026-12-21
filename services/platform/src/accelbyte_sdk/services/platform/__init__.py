# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING

from .campaign_codes import (
    AdminCampaignCodesResource,
)
from .campaigns import (
    AdminCampaignsResource,
)
from .catalog_changes import (
    AdminCatalogChangesResource,
)
from .categories import (
    AdminCategoriesResource,
    CategoriesResource,
)
from .clawback import (
    AdminClawbackResource,
)
from .currencies import (
    AdminCurrenciesResource,
    CurrenciesResource,
)
from .dlc_config import (
    AdminDlcConfigResource,
    DlcConfigResource,
)
from .dlc_records import (
    AdminDlcRecordsResource,
    DlcRecordsResource,
)
from .entitlements import (
    AdminEntitlementsResource,
    EntitlementsResource,
)
from .fulfillment_script import (
    AdminFulfillmentScriptResource,
)
from .fulfillments import (
    AdminFulfillmentsResource,
    FulfillmentsResource,
)
from .iap import (
    AdminIapResource,
    IapResource,
)
from .iap_apple import (
    AdminIapAppleResource,
    IapAppleResource,
)
from .iap_epicgames import (
    AdminIapEpicgamesResource,
    IapEpicgamesResource,
)
from .iap_google import (
    AdminIapGoogleResource,
    IapGoogleResource,
)
from .iap_notifications import (
    AdminIapNotificationsResource,
)
from .iap_oculus import (
    AdminIapOculusResource,
    IapOculusResource,
)
from .iap_playstation import (
    AdminIapPlaystationResource,
    IapPlaystationResource,
)
from .iap_steam import (
    AdminIapSteamResource,
    IapSteamResource,
)
from .iap_subscriptions import (
    AdminIapSubscriptionsResource,
    IapSubscriptionsResource,
)
from .iap_twitch import (
    AdminIapTwitchResource,
    IapTwitchResource,
)
from .iap_xbox import (
    AdminIapXboxResource,
    IapXboxResource,
)
from .invoices import (
    AdminInvoicesResource,
)
from .items import (
    AdminItemsResource,
    ItemsResource,
)
from .key_groups import (
    AdminKeyGroupsResource,
)
from .orders import (
    AdminOrdersResource,
    OrdersResource,
)
from .payment import (
    AdminPaymentResource,
)
from .payment_accounts import (
    PaymentAccountsResource,
)
from .payment_config import (
    AdminPaymentConfigResource,
)
from .payment_station import (
    PaymentStationResource,
)
from .payments import (
    AdminPaymentsResource,
)
from .platform_achievements import (
    AdminPlatformAchievementsResource,
)
from .platform_closure import (
    AdminPlatformClosureResource,
)
from .platform_sessions import (
    AdminPlatformSessionsResource,
)
from .plugin_config import (
    AdminPluginConfigResource,
)
from .revocations import (
    AdminRevocationsResource,
)
from .rewards import (
    AdminRewardsResource,
    RewardsResource,
)
from .sections import (
    AdminSectionsResource,
    SectionsResource,
)
from .stores import (
    AdminStoresResource,
    StoresResource,
)
from .subscriptions import (
    AdminSubscriptionsResource,
    SubscriptionsResource,
)
from .tickets import (
    AdminTicketsResource,
)
from .trades import (
    AdminTradesResource,
)
from .views import (
    AdminViewsResource,
    ViewsResource,
)
from .wallets import (
    AdminWalletsResource,
    WalletsResource,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PlatformAdmin:
    """Admin PLATFORM endpoints, reached through ``platform.admin``."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def campaign_codes(self) -> AdminCampaignCodesResource:
        return AdminCampaignCodesResource(self._sdk)

    @cached_property
    def campaigns(self) -> AdminCampaignsResource:
        return AdminCampaignsResource(self._sdk)

    @cached_property
    def catalog_changes(self) -> AdminCatalogChangesResource:
        return AdminCatalogChangesResource(self._sdk)

    @cached_property
    def categories(self) -> AdminCategoriesResource:
        return AdminCategoriesResource(self._sdk)

    @cached_property
    def clawback(self) -> AdminClawbackResource:
        return AdminClawbackResource(self._sdk)

    @cached_property
    def currencies(self) -> AdminCurrenciesResource:
        return AdminCurrenciesResource(self._sdk)

    @cached_property
    def dlc_config(self) -> AdminDlcConfigResource:
        return AdminDlcConfigResource(self._sdk)

    @cached_property
    def dlc_records(self) -> AdminDlcRecordsResource:
        return AdminDlcRecordsResource(self._sdk)

    @cached_property
    def entitlements(self) -> AdminEntitlementsResource:
        return AdminEntitlementsResource(self._sdk)

    @cached_property
    def fulfillment_script(self) -> AdminFulfillmentScriptResource:
        return AdminFulfillmentScriptResource(self._sdk)

    @cached_property
    def fulfillments(self) -> AdminFulfillmentsResource:
        return AdminFulfillmentsResource(self._sdk)

    @cached_property
    def iap(self) -> AdminIapResource:
        return AdminIapResource(self._sdk)

    @cached_property
    def iap_apple(self) -> AdminIapAppleResource:
        return AdminIapAppleResource(self._sdk)

    @cached_property
    def iap_epicgames(self) -> AdminIapEpicgamesResource:
        return AdminIapEpicgamesResource(self._sdk)

    @cached_property
    def iap_google(self) -> AdminIapGoogleResource:
        return AdminIapGoogleResource(self._sdk)

    @cached_property
    def iap_notifications(self) -> AdminIapNotificationsResource:
        return AdminIapNotificationsResource(self._sdk)

    @cached_property
    def iap_oculus(self) -> AdminIapOculusResource:
        return AdminIapOculusResource(self._sdk)

    @cached_property
    def iap_playstation(self) -> AdminIapPlaystationResource:
        return AdminIapPlaystationResource(self._sdk)

    @cached_property
    def iap_steam(self) -> AdminIapSteamResource:
        return AdminIapSteamResource(self._sdk)

    @cached_property
    def iap_subscriptions(self) -> AdminIapSubscriptionsResource:
        return AdminIapSubscriptionsResource(self._sdk)

    @cached_property
    def iap_twitch(self) -> AdminIapTwitchResource:
        return AdminIapTwitchResource(self._sdk)

    @cached_property
    def iap_xbox(self) -> AdminIapXboxResource:
        return AdminIapXboxResource(self._sdk)

    @cached_property
    def invoices(self) -> AdminInvoicesResource:
        return AdminInvoicesResource(self._sdk)

    @cached_property
    def items(self) -> AdminItemsResource:
        return AdminItemsResource(self._sdk)

    @cached_property
    def key_groups(self) -> AdminKeyGroupsResource:
        return AdminKeyGroupsResource(self._sdk)

    @cached_property
    def orders(self) -> AdminOrdersResource:
        return AdminOrdersResource(self._sdk)

    @cached_property
    def payment(self) -> AdminPaymentResource:
        return AdminPaymentResource(self._sdk)

    @cached_property
    def payment_config(self) -> AdminPaymentConfigResource:
        return AdminPaymentConfigResource(self._sdk)

    @cached_property
    def payments(self) -> AdminPaymentsResource:
        return AdminPaymentsResource(self._sdk)

    @cached_property
    def platform_achievements(self) -> AdminPlatformAchievementsResource:
        return AdminPlatformAchievementsResource(self._sdk)

    @cached_property
    def platform_closure(self) -> AdminPlatformClosureResource:
        return AdminPlatformClosureResource(self._sdk)

    @cached_property
    def platform_sessions(self) -> AdminPlatformSessionsResource:
        return AdminPlatformSessionsResource(self._sdk)

    @cached_property
    def plugin_config(self) -> AdminPluginConfigResource:
        return AdminPluginConfigResource(self._sdk)

    @cached_property
    def revocations(self) -> AdminRevocationsResource:
        return AdminRevocationsResource(self._sdk)

    @cached_property
    def rewards(self) -> AdminRewardsResource:
        return AdminRewardsResource(self._sdk)

    @cached_property
    def sections(self) -> AdminSectionsResource:
        return AdminSectionsResource(self._sdk)

    @cached_property
    def stores(self) -> AdminStoresResource:
        return AdminStoresResource(self._sdk)

    @cached_property
    def subscriptions(self) -> AdminSubscriptionsResource:
        return AdminSubscriptionsResource(self._sdk)

    @cached_property
    def tickets(self) -> AdminTicketsResource:
        return AdminTicketsResource(self._sdk)

    @cached_property
    def trades(self) -> AdminTradesResource:
        return AdminTradesResource(self._sdk)

    @cached_property
    def views(self) -> AdminViewsResource:
        return AdminViewsResource(self._sdk)

    @cached_property
    def wallets(self) -> AdminWalletsResource:
        return AdminWalletsResource(self._sdk)


class Platform:
    """PLATFORM service. Create one with ``Platform(sdk)``.

    Public resources are attributes of this object; admin resources live
    under ``admin``.
    """

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    @cached_property
    def admin(self) -> PlatformAdmin:
        return PlatformAdmin(self._sdk)

    @cached_property
    def categories(self) -> CategoriesResource:
        return CategoriesResource(self._sdk)

    @cached_property
    def currencies(self) -> CurrenciesResource:
        return CurrenciesResource(self._sdk)

    @cached_property
    def dlc_config(self) -> DlcConfigResource:
        return DlcConfigResource(self._sdk)

    @cached_property
    def dlc_records(self) -> DlcRecordsResource:
        return DlcRecordsResource(self._sdk)

    @cached_property
    def entitlements(self) -> EntitlementsResource:
        return EntitlementsResource(self._sdk)

    @cached_property
    def fulfillments(self) -> FulfillmentsResource:
        return FulfillmentsResource(self._sdk)

    @cached_property
    def iap(self) -> IapResource:
        return IapResource(self._sdk)

    @cached_property
    def iap_apple(self) -> IapAppleResource:
        return IapAppleResource(self._sdk)

    @cached_property
    def iap_epicgames(self) -> IapEpicgamesResource:
        return IapEpicgamesResource(self._sdk)

    @cached_property
    def iap_google(self) -> IapGoogleResource:
        return IapGoogleResource(self._sdk)

    @cached_property
    def iap_oculus(self) -> IapOculusResource:
        return IapOculusResource(self._sdk)

    @cached_property
    def iap_playstation(self) -> IapPlaystationResource:
        return IapPlaystationResource(self._sdk)

    @cached_property
    def iap_steam(self) -> IapSteamResource:
        return IapSteamResource(self._sdk)

    @cached_property
    def iap_subscriptions(self) -> IapSubscriptionsResource:
        return IapSubscriptionsResource(self._sdk)

    @cached_property
    def iap_twitch(self) -> IapTwitchResource:
        return IapTwitchResource(self._sdk)

    @cached_property
    def iap_xbox(self) -> IapXboxResource:
        return IapXboxResource(self._sdk)

    @cached_property
    def items(self) -> ItemsResource:
        return ItemsResource(self._sdk)

    @cached_property
    def orders(self) -> OrdersResource:
        return OrdersResource(self._sdk)

    @cached_property
    def payment_accounts(self) -> PaymentAccountsResource:
        return PaymentAccountsResource(self._sdk)

    @cached_property
    def payment_station(self) -> PaymentStationResource:
        return PaymentStationResource(self._sdk)

    @cached_property
    def rewards(self) -> RewardsResource:
        return RewardsResource(self._sdk)

    @cached_property
    def sections(self) -> SectionsResource:
        return SectionsResource(self._sdk)

    @cached_property
    def stores(self) -> StoresResource:
        return StoresResource(self._sdk)

    @cached_property
    def subscriptions(self) -> SubscriptionsResource:
        return SubscriptionsResource(self._sdk)

    @cached_property
    def views(self) -> ViewsResource:
        return ViewsResource(self._sdk)

    @cached_property
    def wallets(self) -> WalletsResource:
        return WalletsResource(self._sdk)


__all__ = ["Platform", "PlatformAdmin"]
