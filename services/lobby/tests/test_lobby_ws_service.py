# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import asyncio
import pytest
from accelbyte_sdk.core.ws import awesome_format
from accelbyte_sdk.services.lobby import ILobbyWsService, LobbyWs, LobbyWsService
from accelbyte_sdk.services.lobby.lobby_ws_models import (
    AcceptFriendsResponse,
    BlockPlayerResponse,
    CancelFriendsResponse,
    CancelMatchmakingResponse,
    FriendsStatusResponse,
    GetAllSessionAttributeResponse,
    GetFriendshipStatusResponse,
    GetSessionAttributeResponse,
    JoinDefaultChannelResponse,
    ListIncomingFriendsResponse,
    ListOfFriendsResponse,
    ListOutgoingFriendsResponse,
    OfflineNotificationResponse,
    PartyChatResponse,
    PartyCreateResponse,
    PartyInfoResponse,
    PartyInviteResponse,
    PartyJoinResponse,
    PartyKickResponse,
    PartyLeaveResponse,
    PartyPromoteLeaderResponse,
    PartyRejectResponse,
    PersonalChatHistoryResponse,
    PersonalChatResponse,
    RefreshTokenResponse,
    RejectFriendsResponse,
    RequestFriendsResponse,
    SendChannelChatResponse,
    SetReadyConsentResponse,
    SetSessionAttributeResponse,
    SetUserStatusResponse,
    StartMatchmakingResponse,
    UnblockPlayerResponse,
    UnfriendResponse,
    UserMetricResponse,
    PartyGetInvitedNotif,
    MatchmakingNotif,
)

# (method_name, call_args, wire_response_type, expected_class)
_ALL_REQUEST_METHODS = [
    ("accept_friends", ("uid1",), "acceptFriendsResponse", AcceptFriendsResponse),
    ("block_player", ("uid1", "ns1"), "blockPlayerResponse", BlockPlayerResponse),
    ("cancel_friends", ("uid1",), "cancelFriendsResponse", CancelFriendsResponse),
    ("cancel_matchmaking", ("gm", "false"), "cancelMatchmakingResponse", CancelMatchmakingResponse),
    ("friends_status", (), "friendsStatusResponse", FriendsStatusResponse),
    ("get_all_session_attribute", (), "getAllSessionAttributeResponse", GetAllSessionAttributeResponse),
    ("get_friendship_status", ("uid1",), "getFriendshipStatusResponse", GetFriendshipStatusResponse),
    ("get_session_attribute", ("key1",), "getSessionAttributeResponse", GetSessionAttributeResponse),
    ("join_default_channel", (), "joinDefaultChannelResponse", JoinDefaultChannelResponse),
    ("list_incoming_friends", (), "listIncomingFriendsResponse", ListIncomingFriendsResponse),
    ("list_of_friends", (), "listOfFriendsResponse", ListOfFriendsResponse),
    ("list_outgoing_friends", (), "listOutgoingFriendsResponse", ListOutgoingFriendsResponse),
    ("offline_notification", (), "offlineNotificationResponse", OfflineNotificationResponse),
    ("party_chat", ("u1", "hello", "now", "u2"), "partyChatResponse", PartyChatResponse),
    ("party_create", (), "partyCreateResponse", PartyCreateResponse),
    ("party_info", (), "partyInfoResponse", PartyInfoResponse),
    ("party_invite", ("uid1",), "partyInviteResponse", PartyInviteResponse),
    ("party_join", ("tok", "pid"), "partyJoinResponse", PartyJoinResponse),
    ("party_kick", ("uid1",), "partyKickResponse", PartyKickResponse),
    ("party_leave", ("false",), "partyLeaveResponse", PartyLeaveResponse),
    ("party_promote_leader", ("uid1",), "partyPromoteLeaderResponse", PartyPromoteLeaderResponse),
    ("party_reject", ("tok", "pid"), "partyRejectResponse", PartyRejectResponse),
    ("personal_chat_history", ("uid1",), "personalChatHistoryResponse", PersonalChatHistoryResponse),
    ("personal_chat", ("u1", "hi", "now", "u2"), "personalChatResponse", PersonalChatResponse),
    ("refresh_token", ("tok",), "refreshTokenResponse", RefreshTokenResponse),
    ("reject_friends", ("uid1",), "rejectFriendsResponse", RejectFriendsResponse),
    ("request_friends", ("uid1",), "requestFriendsResponse", RequestFriendsResponse),
    ("send_channel_chat", ("slug", "msg"), "sendChannelChatResponse", SendChannelChatResponse),
    ("set_ready_consent", ("mid",), "setReadyConsentResponse", SetReadyConsentResponse),
    ("set_session_attribute", ("k", "ns", "v"), "setSessionAttributeResponse", SetSessionAttributeResponse),
    ("set_user_status", ("act", "avail"), "setUserStatusResponse", SetUserStatusResponse),
    ("start_matchmaking", ("x", "gm", "pa", "0", ""), "startMatchmakingResponse", StartMatchmakingResponse),
    ("unblock_player", ("ns", "uid1"), "unblockPlayerResponse", UnblockPlayerResponse),
    ("unfriend", ("uid1",), "unfriendResponse", UnfriendResponse),
    ("user_metric", (), "userMetricResponse", UserMetricResponse),
]


@pytest.fixture
def svc(sdk, conn):
    return LobbyWs(sdk, connection=conn)


def test_lobby_is_the_generated_service_and_implements_interface(sdk, conn):
    lobby = LobbyWs(sdk, connection=conn)
    assert isinstance(lobby, LobbyWsService)
    assert isinstance(lobby, ILobbyWsService)

async def test_party_create_returns_typed_response(conn, svc):
    await svc.connect()

    async def reply():
        await asyncio.sleep(0)
        sent_id = awesome_format.parse(conn.sent[-1])["id"]
        conn.inject(f"type: partyCreateResponse\nid: {sent_id}\ncode: 0\npartyID: p1\nleaderID: u1")

    asyncio.create_task(reply())
    result = await svc.party_create()
    assert result.is_ok()
    resp = result.unwrap()
    assert isinstance(resp, PartyCreateResponse)
    assert resp.party_id == "p1"
    assert resp.leader_id == "u1"
    assert resp.code == 0

async def test_on_party_get_invited_notif_delivers(conn, svc):
    await svc.connect()
    received = []
    async def handler(notif: PartyGetInvitedNotif): received.append(notif)
    svc.on_party_get_invited_notif(handler)
    conn.inject("type: partyGetInvitedNotif\nfrom: user1\ninvitationToken: tok\npartyId: p1")
    await asyncio.sleep(0)
    assert len(received) == 1
    assert received[0].from_ == "user1"
    assert received[0].party_id == "p1"

async def test_off_party_get_invited_notif_stops_delivery(conn, svc):
    await svc.connect()
    received = []
    async def handler(notif): received.append(notif)
    svc.on_party_get_invited_notif(handler)
    svc.off_party_get_invited_notif(handler)
    conn.inject("type: partyGetInvitedNotif\nfrom: user1\ninvitationToken: tok\npartyId: p1")
    await asyncio.sleep(0)
    assert len(received) == 0

async def test_on_matchmaking_notif_delivers(conn, svc):
    await svc.connect()
    received = []
    async def handler(notif: MatchmakingNotif): received.append(notif)
    svc.on_matchmaking_notif(handler)
    conn.inject("type: matchmakingNotif\nstatus: done\nmatchId: m1")
    await asyncio.sleep(0)
    assert len(received) == 1
    assert received[0].status == "done"

async def test_multi_notif_handlers_both_called(conn, svc):
    await svc.connect()
    log = []
    async def h1(n): log.append("h1")
    async def h2(n): log.append("h2")
    svc.on_matchmaking_notif(h1)
    svc.on_matchmaking_notif(h2)
    conn.inject("type: matchmakingNotif\nstatus: x")
    await asyncio.sleep(0)
    assert "h1" in log and "h2" in log

async def test_off_only_removes_specified_handler(conn, svc):
    await svc.connect()
    log = []
    async def h1(n): log.append("h1")
    async def h2(n): log.append("h2")
    svc.on_matchmaking_notif(h1)
    svc.on_matchmaking_notif(h2)
    svc.off_matchmaking_notif(h1)
    conn.inject("type: matchmakingNotif\nstatus: x")
    await asyncio.sleep(0)
    assert log == ["h2"]


@pytest.mark.parametrize("method,args,wire_type,expected_cls", _ALL_REQUEST_METHODS)
async def test_all_request_methods_return_correct_type(method, args, wire_type, expected_cls, conn, svc):
    await svc.connect()

    async def reply():
        await asyncio.sleep(0)
        sent_id = awesome_format.parse(conn.sent[-1])["id"]
        conn.inject(f"type: {wire_type}\nid: {sent_id}\ncode: 0")

    asyncio.create_task(reply())
    result = await getattr(svc, method)(*args)
    assert result.is_ok()
    assert isinstance(result.unwrap(), expected_cls)


@pytest.mark.parametrize(
    "wire_type,register,unregister_name",
    [
        ("requestFriendsNotif", "on_request_friends_notif", None),
        ("acceptFriendsNotif", "on_accept_friends_notif", None),
        ("unfriendNotif", "on_unfriend_notif", None),
    ],
)
async def test_friend_notifs_carry_the_single_friend_id(wire_type, register, unregister_name, conn, svc):
    await svc.connect()
    received = []

    async def handler(notif):
        received.append(notif)

    getattr(svc, register)(handler)
    conn.inject(f"type: {wire_type}\nfriendId: friend-1")
    await asyncio.sleep(0)
    assert len(received) == 1
    assert received[0].friend_id == "friend-1"
    assert isinstance(received[0].friend_id, str)


async def test_list_of_friends_request_sends_no_friend_id(conn, svc):
    await svc.connect()

    async def reply():
        await asyncio.sleep(0)
        sent = awesome_format.parse(conn.sent[-1])
        assert "friendId" not in sent
        conn.inject(f"type: listOfFriendsResponse\nid: {sent['id']}\ncode: 0\nfriendsId: [a,b,]")

    asyncio.create_task(reply())
    result = await svc.list_of_friends()
    assert result.is_ok()
    assert result.unwrap().friends_id == ["a", "b"]


def test_party_models_use_backend_wire_keys_and_typed_fields():
    from accelbyte_sdk.services.lobby.lobby_ws_models import (
        DsNotif,
        PartyDataUpdateNotif,
        PartyInviteNotif,
    )

    inv = PartyInviteNotif.from_fields({"inviterID": "u1", "inviteeID": "u2"})
    assert (inv.inviter_id, inv.invitee_id) == ("u1", "u2")
    upd = PartyDataUpdateNotif.from_fields({"partyId": "p", "leader": "l", "updatedAt": "1763000000"})
    assert upd.leader == "l"
    assert upd.updated_at == 1763000000 and isinstance(upd.updated_at, int)
    ds = DsNotif.from_fields({"alternateIPs": "[1.1.1.1, 2.2.2.2]", "serverVersion": "v1"})
    assert ds.alternate_ips == ["1.1.1.1", "2.2.2.2"]
    assert ds.server_version == "v1"
