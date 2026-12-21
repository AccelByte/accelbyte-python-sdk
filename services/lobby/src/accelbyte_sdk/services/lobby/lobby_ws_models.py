# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass, field
from accelbyte_sdk.core.ws.awesome_format import parse_list as _parse_list


@dataclass
class AcceptFriendsNotif:
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "AcceptFriendsNotif":
        return cls(
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class AcceptFriendsRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "AcceptFriendsRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class AcceptFriendsResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "AcceptFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class BlockPlayerNotif:
    blocked_user_id: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "BlockPlayerNotif":
        return cls(
            blocked_user_id=fields.get("blockedUserId", ""),
            user_id=fields.get("userId", ""),
        )


@dataclass
class BlockPlayerRequest:
    blocked_user_id: str = ""
    id: str = ""
    namespace: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "BlockPlayerRequest":
        return cls(
            blocked_user_id=fields.get("blockedUserId", ""),
            id=fields.get("id", ""),
            namespace=fields.get("namespace", ""),
        )


@dataclass
class BlockPlayerResponse:
    blocked_user_id: str = ""
    code: int = 0
    id: str = ""
    namespace: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "BlockPlayerResponse":
        return cls(
            blocked_user_id=fields.get("blockedUserId", ""),
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            namespace=fields.get("namespace", ""),
        )


@dataclass
class CancelFriendsNotif:
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CancelFriendsNotif":
        return cls(
            user_id=fields.get("userId", ""),
        )


@dataclass
class CancelFriendsRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CancelFriendsRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class CancelFriendsResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CancelFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class CancelMatchmakingRequest:
    game_mode: str = ""
    id: str = ""
    is_temp_party: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CancelMatchmakingRequest":
        return cls(
            game_mode=fields.get("gameMode", ""),
            id=fields.get("id", ""),
            is_temp_party=fields.get("isTempParty", "").strip().lower() == "true",
        )


@dataclass
class CancelMatchmakingResponse:
    code: int = 0
    id: str = ""
    ticket_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CancelMatchmakingResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            ticket_id=fields.get("ticketId", ""),
        )


@dataclass
class ChangeRegionRequest:
    id: str = ""
    region: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ChangeRegionRequest":
        return cls(
            id=fields.get("id", ""),
            region=fields.get("region", ""),
        )


@dataclass
class ChangeRegionResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ChangeRegionResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class ChannelChatNotif:
    channel_slug: str = ""
    from_: str = ""
    payload: str = ""
    sent_at: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ChannelChatNotif":
        return cls(
            channel_slug=fields.get("channelSlug", ""),
            from_=fields.get("from", ""),
            payload=fields.get("payload", ""),
            sent_at=fields.get("sentAt", ""),
        )


@dataclass
class ClearMatchmakingResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ClearMatchmakingResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class ClearPartyMatchmakingRequest:
    id: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ClearPartyMatchmakingRequest":
        return cls(
            id=fields.get("id", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class ConnectNotif:
    lobby_session_id: str = ""
    login_type: str = ""
    reconnect_from_code: int = 0
    sequence_id: int = 0
    sequence_number: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ConnectNotif":
        return cls(
            lobby_session_id=fields.get("lobbySessionID", ""),
            login_type=fields.get("loginType", ""),
            reconnect_from_code=int(fields.get("reconnectFromCode", "0") or "0"),
            sequence_id=int(fields.get("sequenceID", "0") or "0"),
            sequence_number=int(fields.get("sequenceNumber", "0") or "0"),
        )


@dataclass
class CreateDSRequest:
    id: str = ""
    match_id: str = ""
    game_mode: str = ""
    server_name: str = ""
    client_version: str = ""
    region: str = ""
    deployment: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CreateDSRequest":
        return cls(
            id=fields.get("id", ""),
            match_id=fields.get("matchId", ""),
            game_mode=fields.get("gameMode", ""),
            server_name=fields.get("serverName", ""),
            client_version=fields.get("clientVersion", ""),
            region=fields.get("region", ""),
            deployment=fields.get("deployment", ""),
        )


@dataclass
class CreateDSResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "CreateDSResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class DisconnectNotif:
    connection_id: str = ""
    namespace: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "DisconnectNotif":
        return cls(
            connection_id=fields.get("connectionId", ""),
            namespace=fields.get("namespace", ""),
        )


@dataclass
class DsNotif:
    alternate_ips: list[str] = field(default_factory=list)
    custom_attribute: str = ""
    deployment: str = ""
    server_version: str = ""
    image_version: str = ""
    ip: str = ""
    is_ok: bool = False
    is_override_game_version: bool = False
    last_update: str = ""
    match_id: str = ""
    message: str = ""
    namespace: str = ""
    pod_name: str = ""
    port: int = 0
    ports: str = ""
    protocol: str = ""
    provider: str = ""
    region: str = ""
    session_id: str = ""
    status: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "DsNotif":
        return cls(
            alternate_ips=_parse_list(fields.get("alternateIPs", "")),
            custom_attribute=fields.get("customAttribute", ""),
            deployment=fields.get("deployment", ""),
            server_version=fields.get("serverVersion", ""),
            image_version=fields.get("imageVersion", ""),
            ip=fields.get("ip", ""),
            is_ok=fields.get("isOK", "").strip().lower() == "true",
            is_override_game_version=fields.get("isOverrideGameVersion", "")
            .strip()
            .lower()
            == "true",
            last_update=fields.get("lastUpdate", ""),
            match_id=fields.get("matchId", ""),
            message=fields.get("message", ""),
            namespace=fields.get("namespace", ""),
            pod_name=fields.get("podName", ""),
            port=int(fields.get("port", "0") or "0"),
            ports=fields.get("ports", ""),
            protocol=fields.get("protocol", ""),
            provider=fields.get("provider", ""),
            region=fields.get("region", ""),
            session_id=fields.get("sessionId", ""),
            status=fields.get("status", ""),
        )


@dataclass
class ErrorNotif:
    message: str = ""
    id: str = ""
    request_type: str = ""
    code: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ErrorNotif":
        return cls(
            message=fields.get("message", ""),
            id=fields.get("id", ""),
            request_type=fields.get("requestType", ""),
            code=int(fields.get("code", "0") or "0"),
        )


@dataclass
class ExitAllChannel:
    namespace: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ExitAllChannel":
        return cls(
            namespace=fields.get("namespace", ""),
            user_id=fields.get("userId", ""),
        )


@dataclass
class FriendsStatusRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "FriendsStatusRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class FriendsStatusResponse:
    activity: list[str] = field(default_factory=list)
    availability: list[str] = field(default_factory=list)
    code: int = 0
    friends_id: list[str] = field(default_factory=list)
    id: str = ""
    platform: list[str] = field(default_factory=list)
    last_seen_at: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "FriendsStatusResponse":
        return cls(
            activity=_parse_list(fields.get("activity", "")),
            availability=_parse_list(fields.get("availability", "")),
            code=int(fields.get("code", "0") or "0"),
            friends_id=_parse_list(
                fields.get("friendsId") or fields.get("friendIds") or ""
            ),
            id=fields.get("id", ""),
            platform=_parse_list(fields.get("platform", "")),
            last_seen_at=_parse_list(fields.get("lastSeenAt", "")),
        )


@dataclass
class GetAllSessionAttributeRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetAllSessionAttributeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class GetAllSessionAttributeResponse:
    attributes: str = ""
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetAllSessionAttributeResponse":
        return cls(
            attributes=fields.get("attributes", ""),
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class GetBlockedPlayerRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetBlockedPlayerRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class GetBlockedPlayerResponse:
    code: int = 0
    id: str = ""
    blocked_user_ids: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetBlockedPlayerResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            blocked_user_ids=_parse_list(fields.get("blockedUserIds", "")),
        )


@dataclass
class GetFriendshipStatusRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetFriendshipStatusRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class GetFriendshipStatusResponse:
    code: int = 0
    friendship_status: str = ""
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetFriendshipStatusResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            friendship_status=fields.get("friendshipStatus", ""),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class GetSessionAttributeRequest:
    id: str = ""
    key: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetSessionAttributeRequest":
        return cls(
            id=fields.get("id", ""),
            key=fields.get("key", ""),
        )


@dataclass
class GetSessionAttributeResponse:
    code: int = 0
    id: str = ""
    value: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "GetSessionAttributeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            value=fields.get("value", ""),
        )


@dataclass
class Heartbeat:
    pass

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "Heartbeat":
        return cls()


@dataclass
class JoinDefaultChannelRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "JoinDefaultChannelRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class JoinDefaultChannelResponse:
    channel_slug: str = ""
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "JoinDefaultChannelResponse":
        return cls(
            channel_slug=fields.get("channelSlug", ""),
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class ListIncomingFriendsRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListIncomingFriendsRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class ListIncomingFriendsResponse:
    code: int = 0
    id: str = ""
    friends_id: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListIncomingFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friends_id=_parse_list(
                fields.get("friendsId") or fields.get("friendIds") or ""
            ),
        )


@dataclass
class ListIncomingFriendsWithTimeRequest:
    id: str = ""

    @classmethod
    def from_fields(
        cls, fields: dict[str, str]
    ) -> "ListIncomingFriendsWithTimeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class ListIncomingFriendsWithTimeResponse:
    code: int = 0
    id: str = ""
    data: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(
        cls, fields: dict[str, str]
    ) -> "ListIncomingFriendsWithTimeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            data=_parse_list(fields.get("data", "")),
        )


@dataclass
class ListOfFriendsRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListOfFriendsRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class ListOfFriendsResponse:
    code: int = 0
    friends_id: list[str] = field(default_factory=list)
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListOfFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            friends_id=_parse_list(
                fields.get("friendsId") or fields.get("friendIds") or ""
            ),
            id=fields.get("id", ""),
        )


@dataclass
class ListOutgoingFriendsRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListOutgoingFriendsRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class ListOutgoingFriendsResponse:
    code: int = 0
    friends_id: list[str] = field(default_factory=list)
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ListOutgoingFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            friends_id=_parse_list(
                fields.get("friendsId") or fields.get("friendIds") or ""
            ),
            id=fields.get("id", ""),
        )


@dataclass
class ListOutgoingFriendsWithTimeRequest:
    id: str = ""

    @classmethod
    def from_fields(
        cls, fields: dict[str, str]
    ) -> "ListOutgoingFriendsWithTimeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class ListOutgoingFriendsWithTimeResponse:
    code: int = 0
    id: str = ""
    data: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(
        cls, fields: dict[str, str]
    ) -> "ListOutgoingFriendsWithTimeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            data=_parse_list(fields.get("data", "")),
        )


@dataclass
class MatchmakingNotif:
    counter_party_member: list[str] = field(default_factory=list)
    match_id: str = ""
    message: str = ""
    party_member: list[str] = field(default_factory=list)
    duration: int = 0
    status: str = ""
    ticket_id: str = ""
    game_mode: str = ""
    deployment: str = ""
    client_version: str = ""
    joinable: bool = False
    matching_allies: str = ""
    region: str = ""
    error_code: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "MatchmakingNotif":
        return cls(
            counter_party_member=_parse_list(fields.get("counterPartyMember", "")),
            match_id=fields.get("matchId", ""),
            message=fields.get("message", ""),
            party_member=_parse_list(fields.get("partyMember", "")),
            duration=int(fields.get("duration", "0") or "0"),
            status=fields.get("status", ""),
            ticket_id=fields.get("ticketId", ""),
            game_mode=fields.get("gameMode", ""),
            deployment=fields.get("deployment", ""),
            client_version=fields.get("clientVersion", ""),
            joinable=fields.get("joinable", "").strip().lower() == "true",
            matching_allies=fields.get("matchingAllies", ""),
            region=fields.get("region", ""),
            error_code=int(fields.get("errorCode", "0") or "0"),
        )


@dataclass
class MessageNotif:
    from_: str = ""
    id: str = ""
    payload: str = ""
    sent_at: str = ""
    sequence_id: int = 0
    sequence_number: int = 0
    to: str = ""
    topic: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "MessageNotif":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            sent_at=fields.get("sentAt", ""),
            sequence_id=int(fields.get("sequenceID", "0") or "0"),
            sequence_number=int(fields.get("sequenceNumber", "0") or "0"),
            to=fields.get("to", ""),
            topic=fields.get("topic", ""),
        )


@dataclass
class MessageSessionNotif:
    from_: str = ""
    id: str = ""
    payload: str = ""
    sent_at: str = ""
    to: str = ""
    topic: str = ""
    sequence_id: int = 0
    sequence_number: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "MessageSessionNotif":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            sent_at=fields.get("sentAt", ""),
            to=fields.get("to", ""),
            topic=fields.get("topic", ""),
            sequence_id=int(fields.get("sequenceID", "0") or "0"),
            sequence_number=int(fields.get("sequenceNumber", "0") or "0"),
        )


@dataclass
class OfflineNotificationRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "OfflineNotificationRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class OfflineNotificationResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "OfflineNotificationResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class PartyChatNotif:
    from_: str = ""
    id: str = ""
    payload: str = ""
    received_at: str = ""
    to: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyChatNotif":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            received_at=fields.get("receivedAt", ""),
            to=fields.get("to", ""),
        )


@dataclass
class PartyChatRequest:
    from_: str = ""
    id: str = ""
    payload: str = ""
    received_at: str = ""
    to: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyChatRequest":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            received_at=fields.get("receivedAt", ""),
            to=fields.get("to", ""),
        )


@dataclass
class PartyChatResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyChatResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class PartyConnectNotif:
    user_id: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyConnectNotif":
        return cls(
            user_id=fields.get("userID", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyCreateRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyCreateRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class PartyCreateResponse:
    code: int = 0
    id: str = ""
    invitation_token: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    party_id: str = ""
    party_code: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyCreateResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            leader_id=fields.get("leaderID", ""),
            members=_parse_list(fields.get("members", "")),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
            party_code=fields.get("partyCode", ""),
        )


@dataclass
class PartyDataUpdateNotif:
    custom_attribute: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    members: list[str] = field(default_factory=list)
    namespace: str = ""
    party_id: str = ""
    updated_at: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyDataUpdateNotif":
        return cls(
            custom_attribute=fields.get("custom_attribute", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            members=_parse_list(fields.get("members", "")),
            namespace=fields.get("namespace", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
            updated_at=int(fields.get("updatedAt", "0") or "0"),
        )


@dataclass
class PartyDeleteCodeRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyDeleteCodeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class PartyDeleteCodeResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyDeleteCodeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class PartyDisconnectNotif:
    user_id: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyDisconnectNotif":
        return cls(
            user_id=fields.get("userID", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyGenerateCodeRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyGenerateCodeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class PartyGenerateCodeResponse:
    code: int = 0
    id: str = ""
    party_code: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyGenerateCodeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            party_code=fields.get("partyCode", ""),
        )


@dataclass
class PartyGetCodeRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyGetCodeRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class PartyGetCodeResponse:
    code: int = 0
    id: str = ""
    party_code: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyGetCodeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            party_code=fields.get("partyCode", ""),
        )


@dataclass
class PartyGetInvitedNotif:
    from_: str = ""
    invitation_token: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyGetInvitedNotif":
        return cls(
            from_=fields.get("from", ""),
            invitation_token=fields.get("invitationToken", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyInfoRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyInfoRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class PartyInfoResponse:
    code: int = 0
    custom_attributes: str = ""
    id: str = ""
    invitation_token: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    party_id: str = ""
    updated_at: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyInfoResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            custom_attributes=fields.get("custom_attributes", ""),
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            leader_id=fields.get("leaderID", ""),
            members=_parse_list(fields.get("members", "")),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
            updated_at=int(fields.get("updatedAt", "0") or "0"),
        )


@dataclass
class PartyInviteNotif:
    invitee_id: str = ""
    inviter_id: str = ""
    invitee_is_connected: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyInviteNotif":
        return cls(
            invitee_id=fields.get("inviteeID", ""),
            inviter_id=fields.get("inviterID", ""),
            invitee_is_connected=fields.get("inviteeIsConnected", "").strip().lower()
            == "true",
        )


@dataclass
class PartyInviteRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyInviteRequest":
        return cls(
            friend_id=fields.get("friendID", ""),
            id=fields.get("id", ""),
        )


@dataclass
class PartyInviteResponse:
    code: int = 0
    id: str = ""
    invitee_id: str = ""
    invitee_is_connected: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyInviteResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            invitee_id=fields.get("inviteeID", ""),
            invitee_is_connected=fields.get("inviteeIsConnected", "").strip().lower()
            == "true",
        )


@dataclass
class PartyJoinNotif:
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyJoinNotif":
        return cls(
            user_id=fields.get("userID", ""),
        )


@dataclass
class PartyJoinRequest:
    id: str = ""
    invitation_token: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyJoinRequest":
        return cls(
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyJoinResponse:
    code: int = 0
    id: str = ""
    invitation_token: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyJoinResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            leader_id=fields.get("leaderID", ""),
            members=_parse_list(fields.get("members", "")),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyJoinViaCodeRequest:
    id: str = ""
    party_code: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyJoinViaCodeRequest":
        return cls(
            id=fields.get("id", ""),
            party_code=fields.get("partyCode", ""),
        )


@dataclass
class PartyJoinViaCodeResponse:
    code: int = 0
    id: str = ""
    invitation_token: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyJoinViaCodeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            leader_id=fields.get("leaderID", ""),
            members=_parse_list(fields.get("members", "")),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyKickNotif:
    leader_id: str = ""
    party_id: str = ""
    user_id: str = ""
    leader: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyKickNotif":
        return cls(
            leader_id=fields.get("leaderID", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
            user_id=fields.get("userID", ""),
            leader=fields.get("leader", ""),
        )


@dataclass
class PartyKickRequest:
    id: str = ""
    member_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyKickRequest":
        return cls(
            id=fields.get("id", ""),
            member_id=fields.get("memberID", ""),
        )


@dataclass
class PartyKickResponse:
    code: int = 0
    id: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyKickResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            user_id=fields.get("userID", ""),
        )


@dataclass
class PartyLeaveNotif:
    leader_id: str = ""
    user_id: str = ""
    leader: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyLeaveNotif":
        return cls(
            leader_id=fields.get("leaderID", ""),
            user_id=fields.get("userID", ""),
            leader=fields.get("leader", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyLeaveRequest:
    id: str = ""
    ignore_user_registry: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyLeaveRequest":
        return cls(
            id=fields.get("id", ""),
            ignore_user_registry=fields.get("ignoreUserRegistry", "").strip().lower()
            == "true",
        )


@dataclass
class PartyLeaveResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyLeaveResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class PartyNotif:
    sender: str = ""
    topic: str = ""
    payload: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyNotif":
        return cls(
            sender=fields.get("sender", ""),
            topic=fields.get("topic", ""),
            payload=fields.get("payload", ""),
        )


@dataclass
class PartyPromoteLeaderRequest:
    id: str = ""
    new_leader_user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyPromoteLeaderRequest":
        return cls(
            id=fields.get("id", ""),
            new_leader_user_id=fields.get("newLeaderUserId", ""),
        )


@dataclass
class PartyPromoteLeaderResponse:
    code: int = 0
    id: str = ""
    invitation_token: str = ""
    invitees: list[str] = field(default_factory=list)
    leader: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyPromoteLeaderResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            invitees=_parse_list(fields.get("invitees", "")),
            leader=fields.get("leader", ""),
            leader_id=fields.get("leaderID", ""),
            members=_parse_list(fields.get("members", "")),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyRejectNotif:
    leader_id: str = ""
    party_id: str = ""
    user_id: str = ""
    leader: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyRejectNotif":
        return cls(
            leader_id=fields.get("leaderID", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
            user_id=fields.get("userID", ""),
            leader=fields.get("leader", ""),
        )


@dataclass
class PartyRejectRequest:
    id: str = ""
    invitation_token: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyRejectRequest":
        return cls(
            id=fields.get("id", ""),
            invitation_token=fields.get("invitationToken", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartyRejectResponse:
    code: int = 0
    id: str = ""
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartyRejectResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            party_id=fields.get("partyId") or fields.get("partyID", ""),
        )


@dataclass
class PartySendNotifRequest:
    id: str = ""
    topic: str = ""
    payload: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartySendNotifRequest":
        return cls(
            id=fields.get("id", ""),
            topic=fields.get("topic", ""),
            payload=fields.get("payload", ""),
        )


@dataclass
class PartySendNotifResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PartySendNotifResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class PersonalChatHistoryRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PersonalChatHistoryRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class PersonalChatHistoryResponse:
    chat: str = ""
    code: int = 0
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PersonalChatHistoryResponse":
        return cls(
            chat=fields.get("chat", ""),
            code=int(fields.get("code", "0") or "0"),
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class PersonalChatNotif:
    from_: str = ""
    id: str = ""
    payload: str = ""
    received_at: str = ""
    to: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PersonalChatNotif":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            received_at=fields.get("receivedAt", ""),
            to=fields.get("to", ""),
        )


@dataclass
class PersonalChatRequest:
    from_: str = ""
    id: str = ""
    payload: str = ""
    received_at: str = ""
    to: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PersonalChatRequest":
        return cls(
            from_=fields.get("from", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
            received_at=fields.get("receivedAt", ""),
            to=fields.get("to", ""),
        )


@dataclass
class PersonalChatResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "PersonalChatResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class RefreshTokenRequest:
    id: str = ""
    token: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RefreshTokenRequest":
        return cls(
            id=fields.get("id", ""),
            token=fields.get("token", ""),
        )


@dataclass
class RefreshTokenResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RefreshTokenResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class RejectFriendsNotif:
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RejectFriendsNotif":
        return cls(
            user_id=fields.get("userId", ""),
        )


@dataclass
class RejectFriendsRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RejectFriendsRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class RejectFriendsResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RejectFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class RematchmakingNotif:
    ban_duration: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RematchmakingNotif":
        return cls(
            ban_duration=int(fields.get("banDuration", "0") or "0"),
        )


@dataclass
class RequestFriendsByPublicIDRequest:
    id: str = ""
    friend_public_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RequestFriendsByPublicIDRequest":
        return cls(
            id=fields.get("id", ""),
            friend_public_id=fields.get("friendPublicId", ""),
        )


@dataclass
class RequestFriendsByPublicIDResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RequestFriendsByPublicIDResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class RequestFriendsNotif:
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RequestFriendsNotif":
        return cls(
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class RequestFriendsRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RequestFriendsRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class RequestFriendsResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "RequestFriendsResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class SendChannelChatRequest:
    channel_slug: str = ""
    id: str = ""
    payload: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SendChannelChatRequest":
        return cls(
            channel_slug=fields.get("channelSlug", ""),
            id=fields.get("id", ""),
            payload=fields.get("payload", ""),
        )


@dataclass
class SendChannelChatResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SendChannelChatResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class SetReadyConsentNotif:
    match_id: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetReadyConsentNotif":
        return cls(
            match_id=fields.get("matchId", ""),
            user_id=fields.get("userId", ""),
        )


@dataclass
class SetReadyConsentRequest:
    id: str = ""
    match_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetReadyConsentRequest":
        return cls(
            id=fields.get("id", ""),
            match_id=fields.get("matchId", ""),
        )


@dataclass
class SetReadyConsentResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetReadyConsentResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class SetRejectConsentNotif:
    match_id: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetRejectConsentNotif":
        return cls(
            match_id=fields.get("matchId", ""),
            user_id=fields.get("userId", ""),
        )


@dataclass
class SetRejectConsentRequest:
    id: str = ""
    match_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetRejectConsentRequest":
        return cls(
            id=fields.get("id", ""),
            match_id=fields.get("matchId", ""),
        )


@dataclass
class SetRejectConsentResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetRejectConsentResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class SetSessionAttributeRequest:
    id: str = ""
    key: str = ""
    namespace: str = ""
    value: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetSessionAttributeRequest":
        return cls(
            id=fields.get("id", ""),
            key=fields.get("key", ""),
            namespace=fields.get("namespace", ""),
            value=fields.get("value", ""),
        )


@dataclass
class SetSessionAttributeResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetSessionAttributeResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class SetUserStatusRequest:
    activity: str = ""
    availability: str = ""
    id: str = ""
    platform: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetUserStatusRequest":
        return cls(
            activity=fields.get("activity", ""),
            availability=fields.get("availability", ""),
            id=fields.get("id", ""),
            platform=fields.get("platform", ""),
        )


@dataclass
class SetUserStatusResponse:
    code: int = 0
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SetUserStatusResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
        )


@dataclass
class ShutdownNotif:
    message: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "ShutdownNotif":
        return cls(
            message=fields.get("message", ""),
        )


@dataclass
class SignalingP2PNotif:
    destination_id: str = ""
    message: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SignalingP2PNotif":
        return cls(
            destination_id=fields.get("destinationId", ""),
            message=fields.get("message", ""),
            id=fields.get("id", ""),
        )


@dataclass
class StartMatchmakingRequest:
    extra_attributes: str = ""
    game_mode: str = ""
    id: str = ""
    party_attributes: str = ""
    priority: int = 0
    temp_party: str = ""
    ticket_id: str = ""
    server_name: str = ""
    client_version: str = ""
    latencies: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "StartMatchmakingRequest":
        return cls(
            extra_attributes=fields.get("extraAttributes", ""),
            game_mode=fields.get("gameMode", ""),
            id=fields.get("id", ""),
            party_attributes=fields.get("partyAttributes", ""),
            priority=int(fields.get("priority", "0") or "0"),
            temp_party=fields.get("tempParty", ""),
            ticket_id=fields.get("ticketId", ""),
            server_name=fields.get("serverName", ""),
            client_version=fields.get("clientVersion", ""),
            latencies=fields.get("latencies", ""),
        )


@dataclass
class StartMatchmakingResponse:
    code: int = 0
    id: str = ""
    ticket_id: str = ""
    message: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "StartMatchmakingResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            ticket_id=fields.get("ticketId", ""),
            message=fields.get("message", ""),
        )


@dataclass
class SystemComponentsStatus:
    components: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SystemComponentsStatus":
        return cls(
            components=fields.get("components", ""),
        )


@dataclass
class UnblockPlayerNotif:
    unblocked_user_id: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnblockPlayerNotif":
        return cls(
            unblocked_user_id=fields.get("unblockedUserId", ""),
            user_id=fields.get("userId", ""),
        )


@dataclass
class UnblockPlayerRequest:
    id: str = ""
    namespace: str = ""
    unblocked_user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnblockPlayerRequest":
        return cls(
            id=fields.get("id", ""),
            namespace=fields.get("namespace", ""),
            unblocked_user_id=fields.get("unblockedUserId", ""),
        )


@dataclass
class UnblockPlayerResponse:
    code: int = 0
    id: str = ""
    namespace: str = ""
    unblocked_user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnblockPlayerResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            namespace=fields.get("namespace", ""),
            unblocked_user_id=fields.get("unblockedUserId", ""),
        )


@dataclass
class UnfriendNotif:
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnfriendNotif":
        return cls(
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class UnfriendRequest:
    friend_id: str = ""
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnfriendRequest":
        return cls(
            friend_id=fields.get("friendId", ""),
            id=fields.get("id", ""),
        )


@dataclass
class UnfriendResponse:
    code: int = 0
    id: str = ""
    friend_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UnfriendResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            friend_id=fields.get("friendId", ""),
        )


@dataclass
class UserBannedNotification:
    id: str = ""
    code: int = 0
    user_id: str = ""
    namespace: str = ""
    ban: str = ""
    reason: str = ""
    end_date: str = ""
    enable: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UserBannedNotification":
        return cls(
            id=fields.get("id", ""),
            code=int(fields.get("code", "0") or "0"),
            user_id=fields.get("userId", ""),
            namespace=fields.get("namespace", ""),
            ban=fields.get("ban", ""),
            reason=fields.get("reason", ""),
            end_date=fields.get("endDate", ""),
            enable=fields.get("enable", "").strip().lower() == "true",
        )


@dataclass
class UserMetricRequest:
    id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UserMetricRequest":
        return cls(
            id=fields.get("id", ""),
        )


@dataclass
class UserMetricResponse:
    code: int = 0
    id: str = ""
    player_count: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UserMetricResponse":
        return cls(
            code=int(fields.get("code", "0") or "0"),
            id=fields.get("id", ""),
            player_count=int(fields.get("playerCount", "0") or "0"),
        )


@dataclass
class UserStatusNotif:
    activity: str = ""
    availability: str = ""
    last_seen_at: str = ""
    platform: str = ""
    user_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UserStatusNotif":
        return cls(
            activity=fields.get("activity", ""),
            availability=fields.get("availability", ""),
            last_seen_at=fields.get("lastSeenAt", ""),
            platform=fields.get("platform", ""),
            user_id=fields.get("userID", ""),
        )


@dataclass
class UserUnbannedNotification:
    id: str = ""
    code: int = 0
    user_id: str = ""
    ban: str = ""
    reason: str = ""
    end_date: str = ""
    enable: bool = False

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "UserUnbannedNotification":
        return cls(
            id=fields.get("id", ""),
            code=int(fields.get("code", "0") or "0"),
            user_id=fields.get("userId", ""),
            ban=fields.get("ban", ""),
            reason=fields.get("reason", ""),
            end_date=fields.get("endDate", ""),
            enable=fields.get("enable", "").strip().lower() == "true",
        )


@dataclass
class SessionV2MemberData:
    id: str = ""
    status: str = ""
    status_v2: str = ""
    updated_at: str = ""
    platform_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2MemberData":
        return cls(
            id=fields.get("ID", ""),
            status=fields.get("Status", ""),
            status_v2=fields.get("StatusV2", ""),
            updated_at=fields.get("UpdatedAt", ""),
            platform_id=fields.get("PlatformID", ""),
        )


@dataclass
class SessionV2PartyInvited:
    party_id: str = ""
    sender_id: str = ""
    code: str = ""
    expired_at: str = ""
    metadata: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyInvited":
        return cls(
            party_id=fields.get("PartyID", ""),
            sender_id=fields.get("SenderID", ""),
            code=fields.get("Code", ""),
            expired_at=fields.get("ExpiredAt", ""),
            metadata=fields.get("Metadata", ""),
        )


@dataclass
class SessionV2PartyJoined:
    party_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyJoined":
        return cls(
            party_id=fields.get("PartyID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2PartyMembersChanged:
    joiner_id: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyMembersChanged":
        return cls(
            joiner_id=fields.get("JoinerID", ""),
            leader_id=fields.get("LeaderID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2PartyRejected:
    party_id: str = ""
    rejected_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyRejected":
        return cls(
            party_id=fields.get("PartyID", ""),
            rejected_id=fields.get("RejectedID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2PartyCancelled:
    party_id: str = ""
    cancelled_user_i_ds: list[str] = field(default_factory=list)
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyCancelled":
        return cls(
            party_id=fields.get("PartyID", ""),
            cancelled_user_i_ds=_parse_list(fields.get("CancelledUserIDs", "")),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2PartyKicked:
    party_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyKicked":
        return cls(
            party_id=fields.get("PartyID", ""),
        )


@dataclass
class SessionV2PartyUpdated:
    id: str = ""
    namespace: str = ""
    leader_id: str = ""
    configuration_name: str = ""
    created_by: str = ""
    members: list[str] = field(default_factory=list)
    attributes: str = ""
    created_at: str = ""
    updated_at: str = ""
    version: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2PartyUpdated":
        return cls(
            id=fields.get("ID", ""),
            namespace=fields.get("Namespace", ""),
            leader_id=fields.get("LeaderID", ""),
            configuration_name=fields.get("ConfigurationName", ""),
            created_by=fields.get("CreatedBy", ""),
            members=_parse_list(fields.get("Members", "")),
            attributes=fields.get("Attributes", ""),
            created_at=fields.get("CreatedAt", ""),
            updated_at=fields.get("UpdatedAt", ""),
            version=int(fields.get("Version", "0") or "0"),
        )


@dataclass
class SessionV2GameInvited:
    session_id: str = ""
    sender_id: str = ""
    expired_at: str = ""
    metadata: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameInvited":
        return cls(
            session_id=fields.get("SessionID", ""),
            sender_id=fields.get("SenderID", ""),
            expired_at=fields.get("ExpiredAt", ""),
            metadata=fields.get("Metadata", ""),
        )


@dataclass
class SessionV2GameJoined:
    session_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameJoined":
        return cls(
            session_id=fields.get("SessionID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2GameKicked:
    session_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameKicked":
        return cls(
            session_id=fields.get("SessionID", ""),
        )


@dataclass
class SessionV2GameRejected:
    session_id: str = ""
    rejected_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameRejected":
        return cls(
            session_id=fields.get("SessionID", ""),
            rejected_id=fields.get("RejectedID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2GameMembersChanged:
    joiner_id: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameMembersChanged":
        return cls(
            joiner_id=fields.get("JoinerID", ""),
            leader_id=fields.get("LeaderID", ""),
            members=_parse_list(fields.get("Members", "")),
        )


@dataclass
class SessionV2GameUpdated:
    id: str = ""
    namespace: str = ""
    leader_id: str = ""
    members: list[str] = field(default_factory=list)
    attributes: str = ""
    created_at: str = ""
    updated_at: str = ""
    version: int = 0

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameUpdated":
        return cls(
            id=fields.get("ID", ""),
            namespace=fields.get("Namespace", ""),
            leader_id=fields.get("LeaderID", ""),
            members=_parse_list(fields.get("Members", "")),
            attributes=fields.get("Attributes", ""),
            created_at=fields.get("CreatedAt", ""),
            updated_at=fields.get("UpdatedAt", ""),
            version=int(fields.get("Version", "0") or "0"),
        )


@dataclass
class SessionV2GameEnded:
    session_id: str = ""

    @classmethod
    def from_fields(cls, fields: dict[str, str]) -> "SessionV2GameEnded":
        return cls(
            session_id=fields.get("SessionID", ""),
        )


__all__ = [
    "AcceptFriendsNotif",
    "AcceptFriendsRequest",
    "AcceptFriendsResponse",
    "BlockPlayerNotif",
    "BlockPlayerRequest",
    "BlockPlayerResponse",
    "CancelFriendsNotif",
    "CancelFriendsRequest",
    "CancelFriendsResponse",
    "CancelMatchmakingRequest",
    "CancelMatchmakingResponse",
    "ChangeRegionRequest",
    "ChangeRegionResponse",
    "ChannelChatNotif",
    "ClearMatchmakingResponse",
    "ClearPartyMatchmakingRequest",
    "ConnectNotif",
    "CreateDSRequest",
    "CreateDSResponse",
    "DisconnectNotif",
    "DsNotif",
    "ErrorNotif",
    "ExitAllChannel",
    "FriendsStatusRequest",
    "FriendsStatusResponse",
    "GetAllSessionAttributeRequest",
    "GetAllSessionAttributeResponse",
    "GetBlockedPlayerRequest",
    "GetBlockedPlayerResponse",
    "GetFriendshipStatusRequest",
    "GetFriendshipStatusResponse",
    "GetSessionAttributeRequest",
    "GetSessionAttributeResponse",
    "Heartbeat",
    "JoinDefaultChannelRequest",
    "JoinDefaultChannelResponse",
    "ListIncomingFriendsRequest",
    "ListIncomingFriendsResponse",
    "ListIncomingFriendsWithTimeRequest",
    "ListIncomingFriendsWithTimeResponse",
    "ListOfFriendsRequest",
    "ListOfFriendsResponse",
    "ListOutgoingFriendsRequest",
    "ListOutgoingFriendsResponse",
    "ListOutgoingFriendsWithTimeRequest",
    "ListOutgoingFriendsWithTimeResponse",
    "MatchmakingNotif",
    "MessageNotif",
    "MessageSessionNotif",
    "OfflineNotificationRequest",
    "OfflineNotificationResponse",
    "PartyChatNotif",
    "PartyChatRequest",
    "PartyChatResponse",
    "PartyConnectNotif",
    "PartyCreateRequest",
    "PartyCreateResponse",
    "PartyDataUpdateNotif",
    "PartyDeleteCodeRequest",
    "PartyDeleteCodeResponse",
    "PartyDisconnectNotif",
    "PartyGenerateCodeRequest",
    "PartyGenerateCodeResponse",
    "PartyGetCodeRequest",
    "PartyGetCodeResponse",
    "PartyGetInvitedNotif",
    "PartyInfoRequest",
    "PartyInfoResponse",
    "PartyInviteNotif",
    "PartyInviteRequest",
    "PartyInviteResponse",
    "PartyJoinNotif",
    "PartyJoinRequest",
    "PartyJoinResponse",
    "PartyJoinViaCodeRequest",
    "PartyJoinViaCodeResponse",
    "PartyKickNotif",
    "PartyKickRequest",
    "PartyKickResponse",
    "PartyLeaveNotif",
    "PartyLeaveRequest",
    "PartyLeaveResponse",
    "PartyNotif",
    "PartyPromoteLeaderRequest",
    "PartyPromoteLeaderResponse",
    "PartyRejectNotif",
    "PartyRejectRequest",
    "PartyRejectResponse",
    "PartySendNotifRequest",
    "PartySendNotifResponse",
    "PersonalChatHistoryRequest",
    "PersonalChatHistoryResponse",
    "PersonalChatNotif",
    "PersonalChatRequest",
    "PersonalChatResponse",
    "RefreshTokenRequest",
    "RefreshTokenResponse",
    "RejectFriendsNotif",
    "RejectFriendsRequest",
    "RejectFriendsResponse",
    "RematchmakingNotif",
    "RequestFriendsByPublicIDRequest",
    "RequestFriendsByPublicIDResponse",
    "RequestFriendsNotif",
    "RequestFriendsRequest",
    "RequestFriendsResponse",
    "SendChannelChatRequest",
    "SendChannelChatResponse",
    "SetReadyConsentNotif",
    "SetReadyConsentRequest",
    "SetReadyConsentResponse",
    "SetRejectConsentNotif",
    "SetRejectConsentRequest",
    "SetRejectConsentResponse",
    "SetSessionAttributeRequest",
    "SetSessionAttributeResponse",
    "SetUserStatusRequest",
    "SetUserStatusResponse",
    "ShutdownNotif",
    "SignalingP2PNotif",
    "StartMatchmakingRequest",
    "StartMatchmakingResponse",
    "SystemComponentsStatus",
    "UnblockPlayerNotif",
    "UnblockPlayerRequest",
    "UnblockPlayerResponse",
    "UnfriendNotif",
    "UnfriendRequest",
    "UnfriendResponse",
    "UserBannedNotification",
    "UserMetricRequest",
    "UserMetricResponse",
    "UserStatusNotif",
    "UserUnbannedNotification",
    "SessionV2MemberData",
    "SessionV2PartyInvited",
    "SessionV2PartyJoined",
    "SessionV2PartyMembersChanged",
    "SessionV2PartyRejected",
    "SessionV2PartyCancelled",
    "SessionV2PartyKicked",
    "SessionV2PartyUpdated",
    "SessionV2GameInvited",
    "SessionV2GameJoined",
    "SessionV2GameKicked",
    "SessionV2GameRejected",
    "SessionV2GameMembersChanged",
    "SessionV2GameUpdated",
    "SessionV2GameEnded",
]
