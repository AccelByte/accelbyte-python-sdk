# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from typing import Any, Awaitable, Callable, Protocol, runtime_checkable

from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.ws.ws_service_base import WsCodec, WsServiceBase
from accelbyte_sdk.core.ws.awesome_format import AwesomeFormatCodec
from .lobby_ws_message_types import LobbyMsgTypes
from .lobby_ws_models import (
    AcceptFriendsRequest,
    BlockPlayerRequest,
    CancelFriendsRequest,
    CancelMatchmakingRequest,
    ChangeRegionRequest,
    ClearPartyMatchmakingRequest,
    CreateDSRequest,
    FriendsStatusRequest,
    GetAllSessionAttributeRequest,
    GetBlockedPlayerRequest,
    GetFriendshipStatusRequest,
    GetSessionAttributeRequest,
    JoinDefaultChannelRequest,
    ListIncomingFriendsRequest,
    ListIncomingFriendsWithTimeRequest,
    ListOfFriendsRequest,
    ListOutgoingFriendsRequest,
    ListOutgoingFriendsWithTimeRequest,
    OfflineNotificationRequest,
    PartyChatRequest,
    PartyCreateRequest,
    PartyDeleteCodeRequest,
    PartyGenerateCodeRequest,
    PartyGetCodeRequest,
    PartyInfoRequest,
    PartyInviteRequest,
    PartyJoinRequest,
    PartyJoinViaCodeRequest,
    PartyKickRequest,
    PartyLeaveRequest,
    PartyPromoteLeaderRequest,
    PartyRejectRequest,
    PartySendNotifRequest,
    PersonalChatHistoryRequest,
    PersonalChatRequest,
    RefreshTokenRequest,
    RejectFriendsRequest,
    RequestFriendsByPublicIDRequest,
    RequestFriendsRequest,
    SendChannelChatRequest,
    SetReadyConsentRequest,
    SetRejectConsentRequest,
    SetSessionAttributeRequest,
    SetUserStatusRequest,
    StartMatchmakingRequest,
    UnblockPlayerRequest,
    UnfriendRequest,
    UserMetricRequest,
    AcceptFriendsResponse,
    BlockPlayerResponse,
    CancelFriendsResponse,
    CancelMatchmakingResponse,
    ChangeRegionResponse,
    ClearMatchmakingResponse,
    CreateDSResponse,
    FriendsStatusResponse,
    GetAllSessionAttributeResponse,
    GetBlockedPlayerResponse,
    GetFriendshipStatusResponse,
    GetSessionAttributeResponse,
    JoinDefaultChannelResponse,
    ListIncomingFriendsResponse,
    ListIncomingFriendsWithTimeResponse,
    ListOfFriendsResponse,
    ListOutgoingFriendsResponse,
    ListOutgoingFriendsWithTimeResponse,
    OfflineNotificationResponse,
    PartyChatResponse,
    PartyCreateResponse,
    PartyDeleteCodeResponse,
    PartyGenerateCodeResponse,
    PartyGetCodeResponse,
    PartyInfoResponse,
    PartyInviteResponse,
    PartyJoinResponse,
    PartyJoinViaCodeResponse,
    PartyKickResponse,
    PartyLeaveResponse,
    PartyPromoteLeaderResponse,
    PartyRejectResponse,
    PartySendNotifResponse,
    PersonalChatHistoryResponse,
    PersonalChatResponse,
    RefreshTokenResponse,
    RejectFriendsResponse,
    RequestFriendsByPublicIDResponse,
    RequestFriendsResponse,
    SendChannelChatResponse,
    SetReadyConsentResponse,
    SetRejectConsentResponse,
    SetSessionAttributeResponse,
    SetUserStatusResponse,
    StartMatchmakingResponse,
    UnblockPlayerResponse,
    UnfriendResponse,
    UserMetricResponse,
    AcceptFriendsNotif,
    BlockPlayerNotif,
    CancelFriendsNotif,
    ChannelChatNotif,
    ConnectNotif,
    DisconnectNotif,
    DsNotif,
    ErrorNotif,
    Heartbeat,
    MatchmakingNotif,
    MessageNotif,
    MessageSessionNotif,
    PartyChatNotif,
    PartyConnectNotif,
    PartyDataUpdateNotif,
    PartyDisconnectNotif,
    PartyGetInvitedNotif,
    PartyInviteNotif,
    PartyJoinNotif,
    PartyKickNotif,
    PartyLeaveNotif,
    PartyNotif,
    PartyRejectNotif,
    PersonalChatNotif,
    RejectFriendsNotif,
    RematchmakingNotif,
    RequestFriendsNotif,
    SetReadyConsentNotif,
    SetRejectConsentNotif,
    ShutdownNotif,
    SignalingP2PNotif,
    SystemComponentsStatus,
    UnblockPlayerNotif,
    UnfriendNotif,
    UserBannedNotification,
    UserStatusNotif,
    UserUnbannedNotification,
    SessionV2PartyInvited,
    SessionV2PartyJoined,
    SessionV2PartyMembersChanged,
    SessionV2PartyRejected,
    SessionV2PartyCancelled,
    SessionV2PartyKicked,
    SessionV2PartyUpdated,
    SessionV2GameInvited,
    SessionV2GameJoined,
    SessionV2GameKicked,
    SessionV2GameRejected,
    SessionV2GameMembersChanged,
    SessionV2GameUpdated,
    SessionV2GameEnded,
)


# ── Interface Protocol ────────────────────────────────────────────────────────


@runtime_checkable
class ILobbyWsService(Protocol):
    async def connect(self, extra_headers: dict[str, str] | None = None) -> None:
        ...

    async def disconnect(self) -> None:
        ...

    # Request methods
    async def accept_friends(self, friend_id: str) -> Result[AcceptFriendsResponse]:
        ...

    async def block_player(
        self, blocked_user_id: str, namespace: str
    ) -> Result[BlockPlayerResponse]:
        ...

    async def cancel_friends(self, friend_id: str) -> Result[CancelFriendsResponse]:
        ...

    async def cancel_matchmaking(
        self, game_mode: str, is_temp_party: str
    ) -> Result[CancelMatchmakingResponse]:
        ...

    async def change_region(
        self, region: str | None = None
    ) -> Result[ChangeRegionResponse]:
        ...

    async def clear_party_matchmaking(
        self, party_id: str | None = None
    ) -> Result[ClearMatchmakingResponse]:
        ...

    async def create_ds(
        self,
        match_id: str | None = None,
        game_mode: str | None = None,
        server_name: str | None = None,
        client_version: str | None = None,
        region: str | None = None,
        deployment: str | None = None,
    ) -> Result[CreateDSResponse]:
        ...

    async def friends_status(self) -> Result[FriendsStatusResponse]:
        ...

    async def get_all_session_attribute(self) -> Result[GetAllSessionAttributeResponse]:
        ...

    async def get_blocked_player(self) -> Result[GetBlockedPlayerResponse]:
        ...

    async def get_friendship_status(
        self, friend_id: str
    ) -> Result[GetFriendshipStatusResponse]:
        ...

    async def get_session_attribute(
        self, key: str
    ) -> Result[GetSessionAttributeResponse]:
        ...

    async def join_default_channel(self) -> Result[JoinDefaultChannelResponse]:
        ...

    async def list_incoming_friends(self) -> Result[ListIncomingFriendsResponse]:
        ...

    async def list_incoming_friends_with_time(
        self,
    ) -> Result[ListIncomingFriendsWithTimeResponse]:
        ...

    async def list_of_friends(self) -> Result[ListOfFriendsResponse]:
        ...

    async def list_outgoing_friends(self) -> Result[ListOutgoingFriendsResponse]:
        ...

    async def list_outgoing_friends_with_time(
        self,
    ) -> Result[ListOutgoingFriendsWithTimeResponse]:
        ...

    async def offline_notification(self) -> Result[OfflineNotificationResponse]:
        ...

    async def party_chat(
        self, from_: str, payload: str, received_at: str, to: str
    ) -> Result[PartyChatResponse]:
        ...

    async def party_create(self) -> Result[PartyCreateResponse]:
        ...

    async def party_delete_code(self) -> Result[PartyDeleteCodeResponse]:
        ...

    async def party_generate_code(self) -> Result[PartyGenerateCodeResponse]:
        ...

    async def party_get_code(self) -> Result[PartyGetCodeResponse]:
        ...

    async def party_info(self) -> Result[PartyInfoResponse]:
        ...

    async def party_invite(self, friend_id: str) -> Result[PartyInviteResponse]:
        ...

    async def party_join(
        self, invitation_token: str, party_id: str
    ) -> Result[PartyJoinResponse]:
        ...

    async def party_join_via_code(
        self, party_code: str | None = None
    ) -> Result[PartyJoinViaCodeResponse]:
        ...

    async def party_kick(self, member_id: str) -> Result[PartyKickResponse]:
        ...

    async def party_leave(
        self, ignore_user_registry: str
    ) -> Result[PartyLeaveResponse]:
        ...

    async def party_promote_leader(
        self, new_leader_user_id: str
    ) -> Result[PartyPromoteLeaderResponse]:
        ...

    async def party_reject(
        self, invitation_token: str, party_id: str
    ) -> Result[PartyRejectResponse]:
        ...

    async def party_send_notif(
        self, topic: str | None = None, payload: str | None = None
    ) -> Result[PartySendNotifResponse]:
        ...

    async def personal_chat_history(
        self, friend_id: str
    ) -> Result[PersonalChatHistoryResponse]:
        ...

    async def personal_chat(
        self, from_: str, payload: str, received_at: str, to: str
    ) -> Result[PersonalChatResponse]:
        ...

    async def refresh_token(self, token: str) -> Result[RefreshTokenResponse]:
        ...

    async def reject_friends(self, friend_id: str) -> Result[RejectFriendsResponse]:
        ...

    async def request_friends_by_public_id(
        self, friend_public_id: str
    ) -> Result[RequestFriendsByPublicIDResponse]:
        ...

    async def request_friends(self, friend_id: str) -> Result[RequestFriendsResponse]:
        ...

    async def send_channel_chat(
        self, channel_slug: str, payload: str
    ) -> Result[SendChannelChatResponse]:
        ...

    async def set_ready_consent(self, match_id: str) -> Result[SetReadyConsentResponse]:
        ...

    async def set_reject_consent(
        self, match_id: str | None = None
    ) -> Result[SetRejectConsentResponse]:
        ...

    async def set_session_attribute(
        self, key: str, namespace: str, value: str
    ) -> Result[SetSessionAttributeResponse]:
        ...

    async def set_user_status(
        self, activity: str, availability: str, platform: str | None = None
    ) -> Result[SetUserStatusResponse]:
        ...

    async def start_matchmaking(
        self,
        extra_attributes: str,
        game_mode: str,
        party_attributes: str,
        priority: str,
        temp_party: str,
        ticket_id: str | None = None,
        server_name: str | None = None,
        client_version: str | None = None,
        latencies: str | None = None,
    ) -> Result[StartMatchmakingResponse]:
        ...

    async def unblock_player(
        self, namespace: str, unblocked_user_id: str
    ) -> Result[UnblockPlayerResponse]:
        ...

    async def unfriend(self, friend_id: str) -> Result[UnfriendResponse]:
        ...

    async def user_metric(self) -> Result[UserMetricResponse]:
        ...

    # Notification subscriptions
    def on_accept_friends_notif(
        self, handler: Callable[[AcceptFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_accept_friends_notif(
        self, handler: Callable[[AcceptFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_block_player_notif(
        self, handler: Callable[[BlockPlayerNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_block_player_notif(
        self, handler: Callable[[BlockPlayerNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_cancel_friends_notif(
        self, handler: Callable[[CancelFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_cancel_friends_notif(
        self, handler: Callable[[CancelFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_channel_chat_notif(
        self, handler: Callable[[ChannelChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_channel_chat_notif(
        self, handler: Callable[[ChannelChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_connect_notif(
        self, handler: Callable[[ConnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_connect_notif(
        self, handler: Callable[[ConnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_disconnect_notif(
        self, handler: Callable[[DisconnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_disconnect_notif(
        self, handler: Callable[[DisconnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_ds_notif(self, handler: Callable[[DsNotif], Awaitable[None]]) -> None:
        ...

    def off_ds_notif(self, handler: Callable[[DsNotif], Awaitable[None]]) -> None:
        ...

    def on_error_notif(self, handler: Callable[[ErrorNotif], Awaitable[None]]) -> None:
        ...

    def off_error_notif(self, handler: Callable[[ErrorNotif], Awaitable[None]]) -> None:
        ...

    def on_heartbeat(self, handler: Callable[[Heartbeat], Awaitable[None]]) -> None:
        ...

    def off_heartbeat(self, handler: Callable[[Heartbeat], Awaitable[None]]) -> None:
        ...

    def on_matchmaking_notif(
        self, handler: Callable[[MatchmakingNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_matchmaking_notif(
        self, handler: Callable[[MatchmakingNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_message_notif(
        self, handler: Callable[[MessageNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_message_notif(
        self, handler: Callable[[MessageNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_message_session_notif(
        self, handler: Callable[[MessageSessionNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_message_session_notif(
        self, handler: Callable[[MessageSessionNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_chat_notif(
        self, handler: Callable[[PartyChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_chat_notif(
        self, handler: Callable[[PartyChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_connect_notif(
        self, handler: Callable[[PartyConnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_connect_notif(
        self, handler: Callable[[PartyConnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_data_update_notif(
        self, handler: Callable[[PartyDataUpdateNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_data_update_notif(
        self, handler: Callable[[PartyDataUpdateNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_disconnect_notif(
        self, handler: Callable[[PartyDisconnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_disconnect_notif(
        self, handler: Callable[[PartyDisconnectNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_get_invited_notif(
        self, handler: Callable[[PartyGetInvitedNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_get_invited_notif(
        self, handler: Callable[[PartyGetInvitedNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_invite_notif(
        self, handler: Callable[[PartyInviteNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_invite_notif(
        self, handler: Callable[[PartyInviteNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_join_notif(
        self, handler: Callable[[PartyJoinNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_join_notif(
        self, handler: Callable[[PartyJoinNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_kick_notif(
        self, handler: Callable[[PartyKickNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_kick_notif(
        self, handler: Callable[[PartyKickNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_leave_notif(
        self, handler: Callable[[PartyLeaveNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_leave_notif(
        self, handler: Callable[[PartyLeaveNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_party_notif(self, handler: Callable[[PartyNotif], Awaitable[None]]) -> None:
        ...

    def off_party_notif(self, handler: Callable[[PartyNotif], Awaitable[None]]) -> None:
        ...

    def on_party_reject_notif(
        self, handler: Callable[[PartyRejectNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_party_reject_notif(
        self, handler: Callable[[PartyRejectNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_personal_chat_notif(
        self, handler: Callable[[PersonalChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_personal_chat_notif(
        self, handler: Callable[[PersonalChatNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_reject_friends_notif(
        self, handler: Callable[[RejectFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_reject_friends_notif(
        self, handler: Callable[[RejectFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_rematchmaking_notif(
        self, handler: Callable[[RematchmakingNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_rematchmaking_notif(
        self, handler: Callable[[RematchmakingNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_request_friends_notif(
        self, handler: Callable[[RequestFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_request_friends_notif(
        self, handler: Callable[[RequestFriendsNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_set_ready_consent_notif(
        self, handler: Callable[[SetReadyConsentNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_set_ready_consent_notif(
        self, handler: Callable[[SetReadyConsentNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_set_reject_consent_notif(
        self, handler: Callable[[SetRejectConsentNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_set_reject_consent_notif(
        self, handler: Callable[[SetRejectConsentNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_shutdown_notif(
        self, handler: Callable[[ShutdownNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_shutdown_notif(
        self, handler: Callable[[ShutdownNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_signaling_p2p_notif(
        self, handler: Callable[[SignalingP2PNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_signaling_p2p_notif(
        self, handler: Callable[[SignalingP2PNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_system_components_status(
        self, handler: Callable[[SystemComponentsStatus], Awaitable[None]]
    ) -> None:
        ...

    def off_system_components_status(
        self, handler: Callable[[SystemComponentsStatus], Awaitable[None]]
    ) -> None:
        ...

    def on_unblock_player_notif(
        self, handler: Callable[[UnblockPlayerNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_unblock_player_notif(
        self, handler: Callable[[UnblockPlayerNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_unfriend_notif(
        self, handler: Callable[[UnfriendNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_unfriend_notif(
        self, handler: Callable[[UnfriendNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_user_banned_notification(
        self, handler: Callable[[UserBannedNotification], Awaitable[None]]
    ) -> None:
        ...

    def off_user_banned_notification(
        self, handler: Callable[[UserBannedNotification], Awaitable[None]]
    ) -> None:
        ...

    def on_user_status_notif(
        self, handler: Callable[[UserStatusNotif], Awaitable[None]]
    ) -> None:
        ...

    def off_user_status_notif(
        self, handler: Callable[[UserStatusNotif], Awaitable[None]]
    ) -> None:
        ...

    def on_user_unbanned_notification(
        self, handler: Callable[[UserUnbannedNotification], Awaitable[None]]
    ) -> None:
        ...

    def off_user_unbanned_notification(
        self, handler: Callable[[UserUnbannedNotification], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_invited(
        self, handler: Callable[[SessionV2PartyInvited], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_invited(
        self, handler: Callable[[SessionV2PartyInvited], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_joined(
        self, handler: Callable[[SessionV2PartyJoined], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_joined(
        self, handler: Callable[[SessionV2PartyJoined], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_members_changed(
        self, handler: Callable[[SessionV2PartyMembersChanged], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_members_changed(
        self, handler: Callable[[SessionV2PartyMembersChanged], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_rejected(
        self, handler: Callable[[SessionV2PartyRejected], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_rejected(
        self, handler: Callable[[SessionV2PartyRejected], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_cancelled(
        self, handler: Callable[[SessionV2PartyCancelled], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_cancelled(
        self, handler: Callable[[SessionV2PartyCancelled], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_kicked(
        self, handler: Callable[[SessionV2PartyKicked], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_kicked(
        self, handler: Callable[[SessionV2PartyKicked], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_party_updated(
        self, handler: Callable[[SessionV2PartyUpdated], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_party_updated(
        self, handler: Callable[[SessionV2PartyUpdated], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_invited(
        self, handler: Callable[[SessionV2GameInvited], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_invited(
        self, handler: Callable[[SessionV2GameInvited], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_joined(
        self, handler: Callable[[SessionV2GameJoined], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_joined(
        self, handler: Callable[[SessionV2GameJoined], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_kicked(
        self, handler: Callable[[SessionV2GameKicked], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_kicked(
        self, handler: Callable[[SessionV2GameKicked], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_rejected(
        self, handler: Callable[[SessionV2GameRejected], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_rejected(
        self, handler: Callable[[SessionV2GameRejected], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_members_changed(
        self, handler: Callable[[SessionV2GameMembersChanged], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_members_changed(
        self, handler: Callable[[SessionV2GameMembersChanged], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_updated(
        self, handler: Callable[[SessionV2GameUpdated], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_updated(
        self, handler: Callable[[SessionV2GameUpdated], Awaitable[None]]
    ) -> None:
        ...

    def on_session_v2_game_ended(
        self, handler: Callable[[SessionV2GameEnded], Awaitable[None]]
    ) -> None:
        ...

    def off_session_v2_game_ended(
        self, handler: Callable[[SessionV2GameEnded], Awaitable[None]]
    ) -> None:
        ...


# ── Concrete service ──────────────────────────────────────────────────────────


class LobbyWsService(WsServiceBase):
    """Lobby WebSocket service (awesomeformat)."""

    _SERVICE_NAME = "lobby"
    _WS_PATH = "/lobby/"
    _SESSION_HEADER = "X-Ab-LobbySessionId"
    _SEND_AUTH = True
    _SESSION_ID_KEYS = {
        LobbyMsgTypes.CONNECT_NOTIF: (
            "lobbySessionID",
            "lobbySessionId",
        )
    }

    def _new_codec(self) -> WsCodec:
        return AwesomeFormatCodec()

    # ── Request methods ───────────────────────────────────────────────────────

    async def accept_friends(self, friend_id: str) -> Result[AcceptFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.ACCEPT_FRIENDS_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = AcceptFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def block_player(
        self, blocked_user_id: str, namespace: str
    ) -> Result[BlockPlayerResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.BLOCK_PLAYER_REQUEST,
            {"blockedUserId": blocked_user_id or "", "namespace": namespace or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = BlockPlayerResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def cancel_friends(self, friend_id: str) -> Result[CancelFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.CANCEL_FRIENDS_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = CancelFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def cancel_matchmaking(
        self, game_mode: str, is_temp_party: str
    ) -> Result[CancelMatchmakingResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.CANCEL_MATCHMAKING_REQUEST,
            {"gameMode": game_mode or "", "isTempParty": is_temp_party or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = CancelMatchmakingResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def change_region(
        self, region: str | None = None
    ) -> Result[ChangeRegionResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.CHANGE_REGION_REQUEST,
            {"region": region or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ChangeRegionResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def clear_party_matchmaking(
        self, party_id: str | None = None
    ) -> Result[ClearMatchmakingResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.CLEAR_PARTY_MATCHMAKING_REQUEST,
            {"partyID": party_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ClearMatchmakingResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def create_ds(
        self,
        match_id: str | None = None,
        game_mode: str | None = None,
        server_name: str | None = None,
        client_version: str | None = None,
        region: str | None = None,
        deployment: str | None = None,
    ) -> Result[CreateDSResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.CREATE_DS_REQUEST,
            {
                "matchId": match_id or "",
                "gameMode": game_mode or "",
                "serverName": server_name or "",
                "clientVersion": client_version or "",
                "region": region or "",
                "deployment": deployment or "",
            },
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = CreateDSResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def friends_status(self) -> Result[FriendsStatusResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.FRIENDS_STATUS_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = FriendsStatusResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def get_all_session_attribute(self) -> Result[GetAllSessionAttributeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.GET_ALL_SESSION_ATTRIBUTE_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = GetAllSessionAttributeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def get_blocked_player(self) -> Result[GetBlockedPlayerResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.GET_BLOCKED_PLAYER_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = GetBlockedPlayerResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def get_friendship_status(
        self, friend_id: str
    ) -> Result[GetFriendshipStatusResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.GET_FRIENDSHIP_STATUS_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = GetFriendshipStatusResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def get_session_attribute(
        self, key: str
    ) -> Result[GetSessionAttributeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.GET_SESSION_ATTRIBUTE_REQUEST,
            {"key": key or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = GetSessionAttributeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def join_default_channel(self) -> Result[JoinDefaultChannelResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.JOIN_DEFAULT_CHANNEL_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = JoinDefaultChannelResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def list_incoming_friends(self) -> Result[ListIncomingFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.LIST_INCOMING_FRIENDS_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ListIncomingFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def list_incoming_friends_with_time(
        self,
    ) -> Result[ListIncomingFriendsWithTimeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.LIST_INCOMING_FRIENDS_WITH_TIME_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ListIncomingFriendsWithTimeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def list_of_friends(self) -> Result[ListOfFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.LIST_OF_FRIENDS_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ListOfFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def list_outgoing_friends(self) -> Result[ListOutgoingFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.LIST_OUTGOING_FRIENDS_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ListOutgoingFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def list_outgoing_friends_with_time(
        self,
    ) -> Result[ListOutgoingFriendsWithTimeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.LIST_OUTGOING_FRIENDS_WITH_TIME_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = ListOutgoingFriendsWithTimeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def offline_notification(self) -> Result[OfflineNotificationResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.OFFLINE_NOTIFICATION_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = OfflineNotificationResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_chat(
        self, from_: str, payload: str, received_at: str, to: str
    ) -> Result[PartyChatResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_CHAT_REQUEST,
            {
                "from": from_ or "",
                "payload": payload or "",
                "receivedAt": received_at or "",
                "to": to or "",
            },
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyChatResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_create(self) -> Result[PartyCreateResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_CREATE_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyCreateResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_delete_code(self) -> Result[PartyDeleteCodeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_DELETE_CODE_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyDeleteCodeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_generate_code(self) -> Result[PartyGenerateCodeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_GENERATE_CODE_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyGenerateCodeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_get_code(self) -> Result[PartyGetCodeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_GET_CODE_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyGetCodeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_info(self) -> Result[PartyInfoResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_INFO_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyInfoResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_invite(self, friend_id: str) -> Result[PartyInviteResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_INVITE_REQUEST,
            {"friendID": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyInviteResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_join(
        self, invitation_token: str, party_id: str
    ) -> Result[PartyJoinResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_JOIN_REQUEST,
            {"invitationToken": invitation_token or "", "partyID": party_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyJoinResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_join_via_code(
        self, party_code: str | None = None
    ) -> Result[PartyJoinViaCodeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_JOIN_VIA_CODE_REQUEST,
            {"partyCode": party_code or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyJoinViaCodeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_kick(self, member_id: str) -> Result[PartyKickResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_KICK_REQUEST,
            {"memberID": member_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyKickResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_leave(
        self, ignore_user_registry: str
    ) -> Result[PartyLeaveResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_LEAVE_REQUEST,
            {"ignoreUserRegistry": ignore_user_registry or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyLeaveResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_promote_leader(
        self, new_leader_user_id: str
    ) -> Result[PartyPromoteLeaderResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_PROMOTE_LEADER_REQUEST,
            {"newLeaderUserId": new_leader_user_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyPromoteLeaderResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_reject(
        self, invitation_token: str, party_id: str
    ) -> Result[PartyRejectResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_REJECT_REQUEST,
            {"invitationToken": invitation_token or "", "partyID": party_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartyRejectResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def party_send_notif(
        self, topic: str | None = None, payload: str | None = None
    ) -> Result[PartySendNotifResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PARTY_SEND_NOTIF_REQUEST,
            {"topic": topic or "", "payload": payload or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PartySendNotifResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def personal_chat_history(
        self, friend_id: str
    ) -> Result[PersonalChatHistoryResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PERSONAL_CHAT_HISTORY_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PersonalChatHistoryResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def personal_chat(
        self, from_: str, payload: str, received_at: str, to: str
    ) -> Result[PersonalChatResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.PERSONAL_CHAT_REQUEST,
            {
                "from": from_ or "",
                "payload": payload or "",
                "receivedAt": received_at or "",
                "to": to or "",
            },
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = PersonalChatResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def refresh_token(self, token: str) -> Result[RefreshTokenResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.REFRESH_TOKEN_REQUEST,
            {"token": token or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = RefreshTokenResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def reject_friends(self, friend_id: str) -> Result[RejectFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.REJECT_FRIENDS_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = RejectFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def request_friends_by_public_id(
        self, friend_public_id: str
    ) -> Result[RequestFriendsByPublicIDResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.REQUEST_FRIENDS_BY_PUBLIC_ID_REQUEST,
            {"friendPublicId": friend_public_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = RequestFriendsByPublicIDResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def request_friends(self, friend_id: str) -> Result[RequestFriendsResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.REQUEST_FRIENDS_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = RequestFriendsResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def send_channel_chat(
        self, channel_slug: str, payload: str
    ) -> Result[SendChannelChatResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.SEND_CHANNEL_CHAT_REQUEST,
            {"channelSlug": channel_slug or "", "payload": payload or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = SendChannelChatResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def set_ready_consent(self, match_id: str) -> Result[SetReadyConsentResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.SET_READY_CONSENT_REQUEST,
            {"matchId": match_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = SetReadyConsentResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def set_reject_consent(
        self, match_id: str | None = None
    ) -> Result[SetRejectConsentResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.SET_REJECT_CONSENT_REQUEST,
            {"matchId": match_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = SetRejectConsentResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def set_session_attribute(
        self, key: str, namespace: str, value: str
    ) -> Result[SetSessionAttributeResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.SET_SESSION_ATTRIBUTE_REQUEST,
            {"key": key or "", "namespace": namespace or "", "value": value or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = SetSessionAttributeResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def set_user_status(
        self, activity: str, availability: str, platform: str | None = None
    ) -> Result[SetUserStatusResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.SET_USER_STATUS_REQUEST,
            {
                "activity": activity or "",
                "availability": availability or "",
                "platform": platform or "",
            },
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = SetUserStatusResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def start_matchmaking(
        self,
        extra_attributes: str,
        game_mode: str,
        party_attributes: str,
        priority: str,
        temp_party: str,
        ticket_id: str | None = None,
        server_name: str | None = None,
        client_version: str | None = None,
        latencies: str | None = None,
    ) -> Result[StartMatchmakingResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.START_MATCHMAKING_REQUEST,
            {
                "extraAttributes": extra_attributes or "",
                "gameMode": game_mode or "",
                "partyAttributes": party_attributes or "",
                "priority": priority or "",
                "tempParty": temp_party or "",
                "ticketId": ticket_id or "",
                "serverName": server_name or "",
                "clientVersion": client_version or "",
                "latencies": latencies or "",
            },
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = StartMatchmakingResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def unblock_player(
        self, namespace: str, unblocked_user_id: str
    ) -> Result[UnblockPlayerResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.UNBLOCK_PLAYER_REQUEST,
            {"namespace": namespace or "", "unblockedUserId": unblocked_user_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = UnblockPlayerResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def unfriend(self, friend_id: str) -> Result[UnfriendResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.UNFRIEND_REQUEST,
            {"friendId": friend_id or ""},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = UnfriendResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    async def user_metric(self) -> Result[UserMetricResponse]:
        _r = await self._send_request(
            LobbyMsgTypes.USER_METRIC_REQUEST,
            {},
        )
        if _r.is_err():
            return Result.failure(_r.err)
        fields = _r.ok
        resp = UserMetricResponse.from_fields(fields)
        if resp.code != 0:
            return Result.failure(
                ErrorContext(
                    ErrorKind.SERVER_ERROR,
                    fields.get("message", f"lobby error code {resp.code}"),
                )
            )
        return Result.success(resp)

    # ── Notification subscriptions ────────────────────────────────────────────

    def on_accept_friends_notif(
        self, handler: Callable[[AcceptFriendsNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(AcceptFriendsNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("acceptFriendsNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.ACCEPT_FRIENDS_NOTIF, _existing)
        self._notif_wrappers.setdefault("acceptFriendsNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.ACCEPT_FRIENDS_NOTIF, _wrap)

    def off_accept_friends_notif(
        self, handler: Callable[[AcceptFriendsNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("acceptFriendsNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.ACCEPT_FRIENDS_NOTIF, _wrap)

    def on_block_player_notif(
        self, handler: Callable[[BlockPlayerNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(BlockPlayerNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("blockPlayerNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.BLOCK_PLAYER_NOTIF, _existing)
        self._notif_wrappers.setdefault("blockPlayerNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.BLOCK_PLAYER_NOTIF, _wrap)

    def off_block_player_notif(
        self, handler: Callable[[BlockPlayerNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("blockPlayerNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.BLOCK_PLAYER_NOTIF, _wrap)

    def on_cancel_friends_notif(
        self, handler: Callable[[CancelFriendsNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(CancelFriendsNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("cancelFriendsNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.CANCEL_FRIENDS_NOTIF, _existing)
        self._notif_wrappers.setdefault("cancelFriendsNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.CANCEL_FRIENDS_NOTIF, _wrap)

    def off_cancel_friends_notif(
        self, handler: Callable[[CancelFriendsNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("cancelFriendsNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.CANCEL_FRIENDS_NOTIF, _wrap)

    def on_channel_chat_notif(
        self, handler: Callable[[ChannelChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(ChannelChatNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("channelChatNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.CHANNEL_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("channelChatNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.CHANNEL_CHAT_NOTIF, _wrap)

    def off_channel_chat_notif(
        self, handler: Callable[[ChannelChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("channelChatNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.CHANNEL_CHAT_NOTIF, _wrap)

    def on_connect_notif(
        self, handler: Callable[[ConnectNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(ConnectNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("connectNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.CONNECT_NOTIF, _existing)
        self._notif_wrappers.setdefault("connectNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.CONNECT_NOTIF, _wrap)

    def off_connect_notif(
        self, handler: Callable[[ConnectNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("connectNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.CONNECT_NOTIF, _wrap)

    def on_disconnect_notif(
        self, handler: Callable[[DisconnectNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(DisconnectNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("disconnectNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.DISCONNECT_NOTIF, _existing)
        self._notif_wrappers.setdefault("disconnectNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.DISCONNECT_NOTIF, _wrap)

    def off_disconnect_notif(
        self, handler: Callable[[DisconnectNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("disconnectNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.DISCONNECT_NOTIF, _wrap)

    def on_ds_notif(self, handler: Callable[[DsNotif], Awaitable[None]]) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(DsNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("dsNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.DS_NOTIF, _existing)
        self._notif_wrappers.setdefault("dsNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.DS_NOTIF, _wrap)

    def off_ds_notif(self, handler: Callable[[DsNotif], Awaitable[None]]) -> None:
        _wrap = self._notif_wrappers.get("dsNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.DS_NOTIF, _wrap)

    def on_error_notif(self, handler: Callable[[ErrorNotif], Awaitable[None]]) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(ErrorNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("errorNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.ERROR_NOTIF, _existing)
        self._notif_wrappers.setdefault("errorNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.ERROR_NOTIF, _wrap)

    def off_error_notif(self, handler: Callable[[ErrorNotif], Awaitable[None]]) -> None:
        _wrap = self._notif_wrappers.get("errorNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.ERROR_NOTIF, _wrap)

    def on_heartbeat(self, handler: Callable[[Heartbeat], Awaitable[None]]) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(Heartbeat.from_fields(fields))

        _existing = self._notif_wrappers.get("heartbeat", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.HEARTBEAT, _existing)
        self._notif_wrappers.setdefault("heartbeat", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.HEARTBEAT, _wrap)

    def off_heartbeat(self, handler: Callable[[Heartbeat], Awaitable[None]]) -> None:
        _wrap = self._notif_wrappers.get("heartbeat", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.HEARTBEAT, _wrap)

    def on_matchmaking_notif(
        self, handler: Callable[[MatchmakingNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(MatchmakingNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("matchmakingNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.MATCHMAKING_NOTIF, _existing)
        self._notif_wrappers.setdefault("matchmakingNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.MATCHMAKING_NOTIF, _wrap)

    def off_matchmaking_notif(
        self, handler: Callable[[MatchmakingNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("matchmakingNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.MATCHMAKING_NOTIF, _wrap)

    def on_message_notif(
        self, handler: Callable[[MessageNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(MessageNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("messageNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.MESSAGE_NOTIF, _existing)
        self._notif_wrappers.setdefault("messageNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.MESSAGE_NOTIF, _wrap)

    def off_message_notif(
        self, handler: Callable[[MessageNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("messageNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.MESSAGE_NOTIF, _wrap)

    def on_message_session_notif(
        self, handler: Callable[[MessageSessionNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(MessageSessionNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("messageSessionNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.MESSAGE_SESSION_NOTIF, _existing)
        self._notif_wrappers.setdefault("messageSessionNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.MESSAGE_SESSION_NOTIF, _wrap)

    def off_message_session_notif(
        self, handler: Callable[[MessageSessionNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("messageSessionNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.MESSAGE_SESSION_NOTIF, _wrap)

    def on_party_chat_notif(
        self, handler: Callable[[PartyChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyChatNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyChatNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyChatNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_CHAT_NOTIF, _wrap)

    def off_party_chat_notif(
        self, handler: Callable[[PartyChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyChatNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_CHAT_NOTIF, _wrap)

    def on_party_connect_notif(
        self, handler: Callable[[PartyConnectNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyConnectNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyConnectNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_CONNECT_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyConnectNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_CONNECT_NOTIF, _wrap)

    def off_party_connect_notif(
        self, handler: Callable[[PartyConnectNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyConnectNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_CONNECT_NOTIF, _wrap)

    def on_party_data_update_notif(
        self, handler: Callable[[PartyDataUpdateNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyDataUpdateNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyDataUpdateNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_DATA_UPDATE_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyDataUpdateNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_DATA_UPDATE_NOTIF, _wrap)

    def off_party_data_update_notif(
        self, handler: Callable[[PartyDataUpdateNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyDataUpdateNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_DATA_UPDATE_NOTIF, _wrap)

    def on_party_disconnect_notif(
        self, handler: Callable[[PartyDisconnectNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyDisconnectNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyDisconnectNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_DISCONNECT_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyDisconnectNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_DISCONNECT_NOTIF, _wrap)

    def off_party_disconnect_notif(
        self, handler: Callable[[PartyDisconnectNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyDisconnectNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_DISCONNECT_NOTIF, _wrap)

    def on_party_get_invited_notif(
        self, handler: Callable[[PartyGetInvitedNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyGetInvitedNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyGetInvitedNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_GET_INVITED_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyGetInvitedNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_GET_INVITED_NOTIF, _wrap)

    def off_party_get_invited_notif(
        self, handler: Callable[[PartyGetInvitedNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyGetInvitedNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_GET_INVITED_NOTIF, _wrap)

    def on_party_invite_notif(
        self, handler: Callable[[PartyInviteNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyInviteNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyInviteNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_INVITE_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyInviteNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_INVITE_NOTIF, _wrap)

    def off_party_invite_notif(
        self, handler: Callable[[PartyInviteNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyInviteNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_INVITE_NOTIF, _wrap)

    def on_party_join_notif(
        self, handler: Callable[[PartyJoinNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyJoinNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyJoinNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_JOIN_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyJoinNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_JOIN_NOTIF, _wrap)

    def off_party_join_notif(
        self, handler: Callable[[PartyJoinNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyJoinNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_JOIN_NOTIF, _wrap)

    def on_party_kick_notif(
        self, handler: Callable[[PartyKickNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyKickNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyKickNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_KICK_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyKickNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_KICK_NOTIF, _wrap)

    def off_party_kick_notif(
        self, handler: Callable[[PartyKickNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyKickNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_KICK_NOTIF, _wrap)

    def on_party_leave_notif(
        self, handler: Callable[[PartyLeaveNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyLeaveNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyLeaveNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_LEAVE_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyLeaveNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_LEAVE_NOTIF, _wrap)

    def off_party_leave_notif(
        self, handler: Callable[[PartyLeaveNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyLeaveNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_LEAVE_NOTIF, _wrap)

    def on_party_notif(self, handler: Callable[[PartyNotif], Awaitable[None]]) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_NOTIF, _wrap)

    def off_party_notif(self, handler: Callable[[PartyNotif], Awaitable[None]]) -> None:
        _wrap = self._notif_wrappers.get("partyNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_NOTIF, _wrap)

    def on_party_reject_notif(
        self, handler: Callable[[PartyRejectNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PartyRejectNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("partyRejectNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PARTY_REJECT_NOTIF, _existing)
        self._notif_wrappers.setdefault("partyRejectNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PARTY_REJECT_NOTIF, _wrap)

    def off_party_reject_notif(
        self, handler: Callable[[PartyRejectNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("partyRejectNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PARTY_REJECT_NOTIF, _wrap)

    def on_personal_chat_notif(
        self, handler: Callable[[PersonalChatNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(PersonalChatNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("personalChatNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.PERSONAL_CHAT_NOTIF, _existing)
        self._notif_wrappers.setdefault("personalChatNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.PERSONAL_CHAT_NOTIF, _wrap)

    def off_personal_chat_notif(
        self, handler: Callable[[PersonalChatNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("personalChatNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.PERSONAL_CHAT_NOTIF, _wrap)

    def on_reject_friends_notif(
        self, handler: Callable[[RejectFriendsNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(RejectFriendsNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("rejectFriendsNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.REJECT_FRIENDS_NOTIF, _existing)
        self._notif_wrappers.setdefault("rejectFriendsNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.REJECT_FRIENDS_NOTIF, _wrap)

    def off_reject_friends_notif(
        self, handler: Callable[[RejectFriendsNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("rejectFriendsNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.REJECT_FRIENDS_NOTIF, _wrap)

    def on_rematchmaking_notif(
        self, handler: Callable[[RematchmakingNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(RematchmakingNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("rematchmakingNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.REMATCHMAKING_NOTIF, _existing)
        self._notif_wrappers.setdefault("rematchmakingNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.REMATCHMAKING_NOTIF, _wrap)

    def off_rematchmaking_notif(
        self, handler: Callable[[RematchmakingNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("rematchmakingNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.REMATCHMAKING_NOTIF, _wrap)

    def on_request_friends_notif(
        self, handler: Callable[[RequestFriendsNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(RequestFriendsNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("requestFriendsNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.REQUEST_FRIENDS_NOTIF, _existing)
        self._notif_wrappers.setdefault("requestFriendsNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.REQUEST_FRIENDS_NOTIF, _wrap)

    def off_request_friends_notif(
        self, handler: Callable[[RequestFriendsNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("requestFriendsNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.REQUEST_FRIENDS_NOTIF, _wrap)

    def on_set_ready_consent_notif(
        self, handler: Callable[[SetReadyConsentNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SetReadyConsentNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("setReadyConsentNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SET_READY_CONSENT_NOTIF, _existing)
        self._notif_wrappers.setdefault("setReadyConsentNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SET_READY_CONSENT_NOTIF, _wrap)

    def off_set_ready_consent_notif(
        self, handler: Callable[[SetReadyConsentNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("setReadyConsentNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SET_READY_CONSENT_NOTIF, _wrap)

    def on_set_reject_consent_notif(
        self, handler: Callable[[SetRejectConsentNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SetRejectConsentNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("setRejectConsentNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SET_REJECT_CONSENT_NOTIF, _existing)
        self._notif_wrappers.setdefault("setRejectConsentNotif", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.SET_REJECT_CONSENT_NOTIF, _wrap)

    def off_set_reject_consent_notif(
        self, handler: Callable[[SetRejectConsentNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("setRejectConsentNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SET_REJECT_CONSENT_NOTIF, _wrap)

    def on_shutdown_notif(
        self, handler: Callable[[ShutdownNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(ShutdownNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("shutdownNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SHUTDOWN_NOTIF, _existing)
        self._notif_wrappers.setdefault("shutdownNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SHUTDOWN_NOTIF, _wrap)

    def off_shutdown_notif(
        self, handler: Callable[[ShutdownNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("shutdownNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SHUTDOWN_NOTIF, _wrap)

    def on_signaling_p2p_notif(
        self, handler: Callable[[SignalingP2PNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SignalingP2PNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("signalingP2PNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SIGNALING_P2P_NOTIF, _existing)
        self._notif_wrappers.setdefault("signalingP2PNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SIGNALING_P2P_NOTIF, _wrap)

    def off_signaling_p2p_notif(
        self, handler: Callable[[SignalingP2PNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("signalingP2PNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SIGNALING_P2P_NOTIF, _wrap)

    def on_system_components_status(
        self, handler: Callable[[SystemComponentsStatus], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SystemComponentsStatus.from_fields(fields))

        _existing = self._notif_wrappers.get("systemComponentsStatus", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SYSTEM_COMPONENTS_STATUS, _existing)
        self._notif_wrappers.setdefault("systemComponentsStatus", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.SYSTEM_COMPONENTS_STATUS, _wrap)

    def off_system_components_status(
        self, handler: Callable[[SystemComponentsStatus], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("systemComponentsStatus", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SYSTEM_COMPONENTS_STATUS, _wrap)

    def on_unblock_player_notif(
        self, handler: Callable[[UnblockPlayerNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(UnblockPlayerNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("unblockPlayerNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.UNBLOCK_PLAYER_NOTIF, _existing)
        self._notif_wrappers.setdefault("unblockPlayerNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.UNBLOCK_PLAYER_NOTIF, _wrap)

    def off_unblock_player_notif(
        self, handler: Callable[[UnblockPlayerNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("unblockPlayerNotif", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.UNBLOCK_PLAYER_NOTIF, _wrap)

    def on_unfriend_notif(
        self, handler: Callable[[UnfriendNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(UnfriendNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("unfriendNotif", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.UNFRIEND_NOTIF, _existing)
        self._notif_wrappers.setdefault("unfriendNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.UNFRIEND_NOTIF, _wrap)

    def off_unfriend_notif(
        self, handler: Callable[[UnfriendNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("unfriendNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.UNFRIEND_NOTIF, _wrap)

    def on_user_banned_notification(
        self, handler: Callable[[UserBannedNotification], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(UserBannedNotification.from_fields(fields))

        _existing = self._notif_wrappers.get("userBannedNotification", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.USER_BANNED_NOTIFICATION, _existing)
        self._notif_wrappers.setdefault("userBannedNotification", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.USER_BANNED_NOTIFICATION, _wrap)

    def off_user_banned_notification(
        self, handler: Callable[[UserBannedNotification], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("userBannedNotification", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.USER_BANNED_NOTIFICATION, _wrap)

    def on_user_status_notif(
        self, handler: Callable[[UserStatusNotif], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(UserStatusNotif.from_fields(fields))

        _existing = self._notif_wrappers.get("userStatusNotif", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.USER_STATUS_NOTIF, _existing)
        self._notif_wrappers.setdefault("userStatusNotif", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.USER_STATUS_NOTIF, _wrap)

    def off_user_status_notif(
        self, handler: Callable[[UserStatusNotif], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("userStatusNotif", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.USER_STATUS_NOTIF, _wrap)

    def on_user_unbanned_notification(
        self, handler: Callable[[UserUnbannedNotification], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(UserUnbannedNotification.from_fields(fields))

        _existing = self._notif_wrappers.get("userUnbannedNotification", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.USER_UNBANNED_NOTIFICATION, _existing)
        self._notif_wrappers.setdefault("userUnbannedNotification", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.USER_UNBANNED_NOTIFICATION, _wrap)

    def off_user_unbanned_notification(
        self, handler: Callable[[UserUnbannedNotification], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("userUnbannedNotification", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.USER_UNBANNED_NOTIFICATION, _wrap)

    def on_session_v2_party_invited(
        self, handler: Callable[[SessionV2PartyInvited], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyInvited.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyInvited", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_INVITED, _existing)
        self._notif_wrappers.setdefault("OnPartyInvited", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_INVITED, _wrap)

    def off_session_v2_party_invited(
        self, handler: Callable[[SessionV2PartyInvited], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyInvited", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_INVITED, _wrap)

    def on_session_v2_party_joined(
        self, handler: Callable[[SessionV2PartyJoined], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyJoined.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyJoined", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_JOINED, _existing)
        self._notif_wrappers.setdefault("OnPartyJoined", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_JOINED, _wrap)

    def off_session_v2_party_joined(
        self, handler: Callable[[SessionV2PartyJoined], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyJoined", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_JOINED, _wrap)

    def on_session_v2_party_members_changed(
        self, handler: Callable[[SessionV2PartyMembersChanged], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyMembersChanged.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyMembersChanged", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_MEMBERS_CHANGED, _existing)
        self._notif_wrappers.setdefault("OnPartyMembersChanged", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_MEMBERS_CHANGED, _wrap)

    def off_session_v2_party_members_changed(
        self, handler: Callable[[SessionV2PartyMembersChanged], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyMembersChanged", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_MEMBERS_CHANGED, _wrap)

    def on_session_v2_party_rejected(
        self, handler: Callable[[SessionV2PartyRejected], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyRejected.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyRejected", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_REJECTED, _existing)
        self._notif_wrappers.setdefault("OnPartyRejected", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_REJECTED, _wrap)

    def off_session_v2_party_rejected(
        self, handler: Callable[[SessionV2PartyRejected], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyRejected", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_REJECTED, _wrap)

    def on_session_v2_party_cancelled(
        self, handler: Callable[[SessionV2PartyCancelled], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyCancelled.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyCancelled", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_CANCELLED, _existing)
        self._notif_wrappers.setdefault("OnPartyCancelled", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_CANCELLED, _wrap)

    def off_session_v2_party_cancelled(
        self, handler: Callable[[SessionV2PartyCancelled], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyCancelled", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_CANCELLED, _wrap)

    def on_session_v2_party_kicked(
        self, handler: Callable[[SessionV2PartyKicked], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyKicked.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyKicked", {}).pop(id(handler), None)
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_KICKED, _existing)
        self._notif_wrappers.setdefault("OnPartyKicked", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_KICKED, _wrap)

    def off_session_v2_party_kicked(
        self, handler: Callable[[SessionV2PartyKicked], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyKicked", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_KICKED, _wrap)

    def on_session_v2_party_updated(
        self, handler: Callable[[SessionV2PartyUpdated], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2PartyUpdated.from_fields(fields))

        _existing = self._notif_wrappers.get("OnPartyUpdated", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_UPDATED, _existing)
        self._notif_wrappers.setdefault("OnPartyUpdated", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_PARTY_UPDATED, _wrap)

    def off_session_v2_party_updated(
        self, handler: Callable[[SessionV2PartyUpdated], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnPartyUpdated", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_PARTY_UPDATED, _wrap)

    def on_session_v2_game_invited(
        self, handler: Callable[[SessionV2GameInvited], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameInvited.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionInvited", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_INVITED, _existing)
        self._notif_wrappers.setdefault("OnSessionInvited", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_INVITED, _wrap)

    def off_session_v2_game_invited(
        self, handler: Callable[[SessionV2GameInvited], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionInvited", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_INVITED, _wrap)

    def on_session_v2_game_joined(
        self, handler: Callable[[SessionV2GameJoined], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameJoined.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionJoined", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_JOINED, _existing)
        self._notif_wrappers.setdefault("OnSessionJoined", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_JOINED, _wrap)

    def off_session_v2_game_joined(
        self, handler: Callable[[SessionV2GameJoined], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionJoined", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_JOINED, _wrap)

    def on_session_v2_game_kicked(
        self, handler: Callable[[SessionV2GameKicked], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameKicked.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionKicked", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_KICKED, _existing)
        self._notif_wrappers.setdefault("OnSessionKicked", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_KICKED, _wrap)

    def off_session_v2_game_kicked(
        self, handler: Callable[[SessionV2GameKicked], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionKicked", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_KICKED, _wrap)

    def on_session_v2_game_rejected(
        self, handler: Callable[[SessionV2GameRejected], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameRejected.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionRejected", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_REJECTED, _existing)
        self._notif_wrappers.setdefault("OnSessionRejected", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_REJECTED, _wrap)

    def off_session_v2_game_rejected(
        self, handler: Callable[[SessionV2GameRejected], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionRejected", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_REJECTED, _wrap)

    def on_session_v2_game_members_changed(
        self, handler: Callable[[SessionV2GameMembersChanged], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameMembersChanged.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionMembersChanged", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_MEMBERS_CHANGED, _existing)
        self._notif_wrappers.setdefault("OnSessionMembersChanged", {})[
            id(handler)
        ] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_MEMBERS_CHANGED, _wrap)

    def off_session_v2_game_members_changed(
        self, handler: Callable[[SessionV2GameMembersChanged], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionMembersChanged", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_MEMBERS_CHANGED, _wrap)

    def on_session_v2_game_updated(
        self, handler: Callable[[SessionV2GameUpdated], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameUpdated.from_fields(fields))

        _existing = self._notif_wrappers.get("OnGameSessionUpdated", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_UPDATED, _existing)
        self._notif_wrappers.setdefault("OnGameSessionUpdated", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_UPDATED, _wrap)

    def off_session_v2_game_updated(
        self, handler: Callable[[SessionV2GameUpdated], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnGameSessionUpdated", {}).pop(
            id(handler), None
        )
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_UPDATED, _wrap)

    def on_session_v2_game_ended(
        self, handler: Callable[[SessionV2GameEnded], Awaitable[None]]
    ) -> None:
        async def _wrap(fields: dict[str, str]) -> None:
            await handler(SessionV2GameEnded.from_fields(fields))

        _existing = self._notif_wrappers.get("OnSessionEnded", {}).pop(
            id(handler), None
        )
        if _existing:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_ENDED, _existing)
        self._notif_wrappers.setdefault("OnSessionEnded", {})[id(handler)] = _wrap
        self.subscribe(LobbyMsgTypes.SESSION_V2_GAME_ENDED, _wrap)

    def off_session_v2_game_ended(
        self, handler: Callable[[SessionV2GameEnded], Awaitable[None]]
    ) -> None:
        _wrap = self._notif_wrappers.get("OnSessionEnded", {}).pop(id(handler), None)
        if _wrap:
            self.unsubscribe(LobbyMsgTypes.SESSION_V2_GAME_ENDED, _wrap)
