# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsConfigReq:
    """Request to create or update the lobby service configuration for a namespace."""

    allow_invite_non_connected_user: bool | None = None
    """Whether users who are not connected to the lobby can receive party invitations."""
    allow_join_party_during_matchmaking: bool | None = None
    """Whether users can join a party while matchmaking is in progress."""
    auto_kick_on_disconnect: bool | None = None
    """Whether users are automatically removed from their party when they disconnect."""
    auto_kick_on_disconnect_delay: int | None = None
    """Delay in milliseconds before the server removes a disconnected user from their party."""
    cancel_ticket_on_disconnect: bool | None = None
    """Whether the server cancels matchmaking tickets when the user disconnects."""
    chat_rate_limit_burst: int | None = None
    """Number of chat messages allowed in a burst before rate limiting applies."""
    chat_rate_limit_duration: int | None = None
    """Duration in nanoseconds for measuring the chat rate limit burst."""
    concurrent_users_limit: int | None = None
    """Number of concurrent connected users allowed for this namespace."""
    disable_invitation_on_join_party: bool | None = None
    """Whether joining a party disables party invitations."""
    enable_chat: bool | None = None
    """Whether in-lobby chat is active for this namespace."""
    entitlement_check: bool | None = None
    """Whether users must pass entitlement verification before connecting to the lobby."""
    entitlement_item_id: str | None = None
    """Item ID of the entitlement users must hold when entitlement check is active."""
    general_rate_limit_burst: int | None = None
    """Number of general lobby requests allowed in a burst before rate limiting applies."""
    general_rate_limit_duration: int | None = None
    """Duration in nanoseconds for measuring the general rate limit burst."""
    keep_presence_activity_on_disconnect: bool | None = None
    """Whether the user's presence activity persists after disconnecting."""
    max_ds_wait_time: int | None = None
    """Time in seconds to wait for a dedicated server to become available."""
    max_friends_limit: int | None = None
    """Number of friends a user can have in this namespace."""
    max_party_member: int | None = None
    """Number of members allowed in a party."""
    profanity_filter: bool | None = None
    """Whether profanity filtering is active for chat messages."""
    ready_consent_timeout: int | None = None
    """Timeout in seconds for players to confirm readiness before the server cancels the match."""
    request_metadata_max_size: int | None = None
    """Size in bytes of request metadata attached to matchmaking tickets."""
    unregister_delay: int | None = None
    """Delay in seconds before a disconnected user's session is fully unregistered."""
    ws_read_timeout: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsConfigReq":
        return cls(
            allow_invite_non_connected_user=d.get("allowInviteNonConnectedUser"),
            allow_join_party_during_matchmaking=d.get(
                "allowJoinPartyDuringMatchmaking"
            ),
            auto_kick_on_disconnect=d.get("autoKickOnDisconnect"),
            auto_kick_on_disconnect_delay=d.get("autoKickOnDisconnectDelay"),
            cancel_ticket_on_disconnect=d.get("cancelTicketOnDisconnect"),
            chat_rate_limit_burst=d.get("chatRateLimitBurst"),
            chat_rate_limit_duration=d.get("chatRateLimitDuration"),
            concurrent_users_limit=d.get("concurrentUsersLimit"),
            disable_invitation_on_join_party=d.get("disableInvitationOnJoinParty"),
            enable_chat=d.get("enableChat"),
            entitlement_check=d.get("entitlementCheck"),
            entitlement_item_id=d.get("entitlementItemID"),
            general_rate_limit_burst=d.get("generalRateLimitBurst"),
            general_rate_limit_duration=d.get("generalRateLimitDuration"),
            keep_presence_activity_on_disconnect=d.get(
                "keepPresenceActivityOnDisconnect"
            ),
            max_ds_wait_time=d.get("maxDSWaitTime"),
            max_friends_limit=d.get("maxFriendsLimit"),
            max_party_member=d.get("maxPartyMember"),
            profanity_filter=d.get("profanityFilter"),
            ready_consent_timeout=d.get("readyConsentTimeout"),
            request_metadata_max_size=d.get("requestMetadataMaxSize"),
            unregister_delay=d.get("unregisterDelay"),
            ws_read_timeout=d.get("wsReadTimeout"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.allow_invite_non_connected_user is not None:
            out["allowInviteNonConnectedUser"] = self.allow_invite_non_connected_user
        if self.allow_join_party_during_matchmaking is not None:
            out[
                "allowJoinPartyDuringMatchmaking"
            ] = self.allow_join_party_during_matchmaking
        if self.auto_kick_on_disconnect is not None:
            out["autoKickOnDisconnect"] = self.auto_kick_on_disconnect
        if self.auto_kick_on_disconnect_delay is not None:
            out["autoKickOnDisconnectDelay"] = self.auto_kick_on_disconnect_delay
        if self.cancel_ticket_on_disconnect is not None:
            out["cancelTicketOnDisconnect"] = self.cancel_ticket_on_disconnect
        if self.chat_rate_limit_burst is not None:
            out["chatRateLimitBurst"] = self.chat_rate_limit_burst
        if self.chat_rate_limit_duration is not None:
            out["chatRateLimitDuration"] = self.chat_rate_limit_duration
        if self.concurrent_users_limit is not None:
            out["concurrentUsersLimit"] = self.concurrent_users_limit
        if self.disable_invitation_on_join_party is not None:
            out["disableInvitationOnJoinParty"] = self.disable_invitation_on_join_party
        if self.enable_chat is not None:
            out["enableChat"] = self.enable_chat
        if self.entitlement_check is not None:
            out["entitlementCheck"] = self.entitlement_check
        if self.entitlement_item_id is not None:
            out["entitlementItemID"] = self.entitlement_item_id
        if self.general_rate_limit_burst is not None:
            out["generalRateLimitBurst"] = self.general_rate_limit_burst
        if self.general_rate_limit_duration is not None:
            out["generalRateLimitDuration"] = self.general_rate_limit_duration
        if self.keep_presence_activity_on_disconnect is not None:
            out[
                "keepPresenceActivityOnDisconnect"
            ] = self.keep_presence_activity_on_disconnect
        if self.max_ds_wait_time is not None:
            out["maxDSWaitTime"] = self.max_ds_wait_time
        if self.max_friends_limit is not None:
            out["maxFriendsLimit"] = self.max_friends_limit
        if self.max_party_member is not None:
            out["maxPartyMember"] = self.max_party_member
        if self.profanity_filter is not None:
            out["profanityFilter"] = self.profanity_filter
        if self.ready_consent_timeout is not None:
            out["readyConsentTimeout"] = self.ready_consent_timeout
        if self.request_metadata_max_size is not None:
            out["requestMetadataMaxSize"] = self.request_metadata_max_size
        if self.unregister_delay is not None:
            out["unregisterDelay"] = self.unregister_delay
        if self.ws_read_timeout is not None:
            out["wsReadTimeout"] = self.ws_read_timeout
        return out
