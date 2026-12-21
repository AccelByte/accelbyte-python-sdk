# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreatePartyRequest,
    ApimodelsDeleteBulkPartySessionRequest,
    ApimodelsDeleteBulkPartySessionsAPIResponse,
    ApimodelsGetPasswordResponse,
    ApimodelsJoinByCodeRequest,
    ApimodelsJoinSessionRequest,
    ApimodelsKickResponse,
    ApimodelsPartyQueryResponse,
    ApimodelsPartySessionResponse,
    ApimodelsPromoteLeaderRequest,
    ApimodelsSessionInviteRequest,
    ApimodelsSessionInviteResponse,
    ApimodelsUpdatePartyRequest,
    ApimodelsUpdatePasswordRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class PartiesResource:
    """Public parties endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def join_by_code(
        self,
        *,
        body: ApimodelsJoinByCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Joins a party using an invite code

        Join a party by code. The user can join a party as long as the code is valid

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/users/me/join/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def get(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Retrieves party details

        Returns details for the specified party, including members and configuration.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [READ]

        Args:
            namespace: Game namespace
            party_id: Party ID to retrieve.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def set(
        self,
        *,
        party_id: str,
        body: ApimodelsUpdatePartyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Updates a party

        Updates party data, this operation overwrites the stored party data.

        Only the party's leader can update the join type.
        To update only specified fields, please use the Patch Party operation:
        method: PATCH

        Reserved attributes key:
        1. preference: used to store preference of the leader and this is non-replaceable to keep the initial behavior of
        the session regardless the leader changes.
        2. NATIVESESSIONTITLE: used for session sync, to define name of session displayed on PlayStation system UI.
        - ttlHours is how long the session will active, max value is 168 hours

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Party ID to update.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def update(
        self,
        *,
        party_id: str,
        body: ApimodelsUpdatePartyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Applies partial field updates to the specified party

        Update specified fields from party data. Note: Only the party's leader can update the join type.

        Reserved attributes key:
        1. preference: used to store preference of the leader and this is non-replaceable to keep the initial behavior of
        the session regardless the leader changes.
        2. NATIVESESSIONTITLE: used for session sync, to define name of session displayed on PlayStation system UI.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Party ID to update.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def generate_code(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Generates an invite code for a party

        Generate a new code for the party. Only leader can generate a code.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Party ID to generate invite code for.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def revoke_code(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Revokes the party invite code

        Revoke code of the party. Only leader can revoke a code.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Party ID to revoke invite code for.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def invite(
        self,
        *,
        party_id: str,
        body: ApimodelsSessionInviteRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsSessionInviteResponse]:
        """Invites a user to a party

        Invite a user to a party.
        platformID represents the native platform of the invitee. returns the corresponding native platform user ID.
        supported platforms:
        - STEAM
        - XBOX
        - PSN
        Metadata is optional parameter sent with the invitation notification but not permanently stored in the party.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [CREATE]

        Args:
            namespace: Game namespace
            party_id: Party ID to invite the user to.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/invite"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsSessionInviteResponse.from_dict)

    async def set_leader(
        self,
        *,
        party_id: str,
        body: ApimodelsPromoteLeaderRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Promotes a new party leader for the specified party

        Promotes a party member to be a party leader. Only leader can promote a new leader.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/leader"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def get_password(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGetPasswordResponse]:
        """Get password of a password-protected party.

        Get the plaintext password of a PASSWORD_PROTECTED party. Only active members of the party may call this endpoint.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [READ]

        Args:
            namespace: Namespace
            party_id: Party ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGetPasswordResponse.from_dict)

    async def update_password(
        self,
        *,
        party_id: str,
        body: ApimodelsUpdatePasswordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Update password of a password-protected party.

        Update the password of a PASSWORD_PROTECTED party. Only the party leader may call this endpoint.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [UPDATE]

        Args:
            namespace: Namespace
            party_id: Party ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def join(
        self,
        *,
        party_id: str,
        body: ApimodelsJoinSessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Joins a party by invitation or open joinability

        Join a party. The user can join a party by accepting an invitation, or join any party with an 'open' joinable setting.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [CREATE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/users/me/join"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def leave(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Leaves the specified party

        Removes the current user from the specified party.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/users/me/leave"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reject_invitation(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Rejects an invitation to the specified party

        Rejects a pending invitation to the specified party for the current user.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/users/me/reject"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def cancel_invitation(
        self,
        *,
        party_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a pending invitation for the specified user

        Cancels a pending party invitation for the specified user.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/users/{userId}/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def kick(
        self,
        *,
        party_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsKickResponse]:
        """Kicks the specified player from the party

        Kick a player from a party. Requires invoker to be the party leader.

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/users/{userId}/kick"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsKickResponse.from_dict)

    async def create(
        self,
        *,
        body: ApimodelsCreatePartyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsPartySessionResponse]:
        """Creates a new party and adds the requester as leader

        The service generates a join code automatically when the party is joinable.

        A user can be in 1 party at a time, so the service removes the requester from their previous party (if any) and adds them to this newly created party as leader.

        Session configuration name is optional.
        Default configuration name if empty:
        {
        'name': 'default',
        'type': 'NONE',
        'joinability': 'OPEN',
        'minPlayers': 1,
        'maxPlayers': 8,
        'inviteTimeout': 60,
        'inactiveTimeout': 60,
        'textChat': false
        }
        When the caller provides a session configuration name, the service refers to the template for these empty fields:
        - textChat
        - minPlayers
        - maxPlayers
        - inviteTimeout
        - inactiveTimeout
        - type
        - joinability
        - configurationName
        - attributes

        Supported platforms:
        1. STEAM
        2. PSN
        3. XBOX

        Reserved attributes key:
        1. preference: used to store preference of the leader and this is non-replaceable and keeps the initial behavior of
        the session regardless the leader changes.
        2. NATIVESESSIONTITLE: used for session sync, to define name of session displayed on PlayStation system UI.

        Session has 2 fields for user status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.

        User statuses:
        1. INVITED: by default, to join a session (except session with OPEN joinability or if session configuration has 'autoJoin' sets to True) a user will receive an invite. The invitee will have the chance to respond within 'inviteTimeout' which you can configure through session configuration.
        2. TIMEOUT: when a user is invited to a session, they will receive an invite. Unless 'disableResendInvite' sets to True in the session configuration, the user will also receive invite reminder every 30s until they respond to the invite.
        3. REJECTED: when a user rejects an invite. To rejoin an INVITE_ONLY session, they will need to be re-invited and accept the invite.
        4. JOINED: there are few ways of a user to join a session, by invite, direct join (depends on session joinability) or join by code. upon invite, once a user accepts an invite, their status will be changed to JOINED.
        5. LEFT: user can leave a session. in case of party, a user can only be in 1 party at a time. therefore when they decide to create or join another party, they will be automatically removed from their initial party and their status will be changed to LEFT.
        6. KICKED: only party leader can kick a member.
        7. DISCONNECTED: if user still have reserved seat in the session and they disconnect lobby websocket, their status in the session will be changed to DISCONNECTED and field 'members.previousStatus' of that user will contains the initial status before they disconnect lobby websocket. the user will be given chance to reconnect within 'inactiveTimeout' which you can configure through session configuration.
        8. CONNECTED: when a user reconnect their lobby websocket, their status will change from DISCONNECTED to CONNECTED, only if they previously JOINED session. if they were on INVITED state before the disconnect happened, the user's status will return back to INVITED after they reconnect.
        9. DROPPED: when 'inactiveTimeout' is due and user never re-establish their websocket connection, we will drop them from the session.
        10. TERMINATED: only applies to game session. If a game session (match) is ended, DS will end/delete the session and we will mark all remaining users' status to be TERMINATED.
        11. CANCELLED: when a session joinability changes to CLOSED, any remaining invites will be canceled.

        User is considered as active if they're present in the session, which their status either CONNECTED or JOINED.
        User has a reserved seat in the session if their status either INVITED, JOINED, CONNECTED, DISCONNECTED. When user's' status change to other than these mentioned statuses, we will release the seat for other players to occupy.

        Managing the relation between session and lobby websocket connection:
        - Session relies on lobby to consider player's connection health to our backend. therefore a disruption to lobby websocket will be reflected in the user's status in all of their session(s).
        - If user still have a reserved seat in the session and they disconnect lobby websocket, their status in session(s) will be changed to DISCONNECTED and field 'members.previousStatus' of that user will contains the initial status before they disconnect lobby websocket. This 'members.previousStatus' used to track user's previous status before they disconnect websocket, since we still reserve a seat for them, therefore this field will be empty again after they websocket.
        - If the disconnected user is the leader of the session they're disconnected from, we will wait until 'leaderElectionGracePeriod' is due, to promote the next oldest member as the new leader of the session. You can configure 'leaderElectionGracePeriod' through session configuration.
        - The user will be given chance to reconnect within 'inactiveTimeout' which you can configure through session configuration. If until 'inactiveTimeout' is due and the user doesn't reconnect their websocket, they will be removed from session and their status will change to DROPPED. If the dropped user was the leader of the session, we will promote the next oldest member as leader.
        - By default, we will update user's status to what it was before disconnect, when the user reconnects lobby websocket, unless 'manualRejoin' sets to True in the session configuration. When 'manualRejoin' is enabled, after lobby websocket reconnect, the game client will need to manually invoke join session again to rejoin the session.
        - If the user was on INVITED state before the disconnect happened, the user's status will return back to INVITED after they reconnect.
        - ttlHours is how long the session will active, max value is 168 hours

        Required permission: NAMESPACE:{namespace}:SESSION:PARTY [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/party"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartySessionResponse.from_dict)

    async def list_my(
        self,
        *,
        order: str | None = None,
        order_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartyQueryResponse]:
        """Retrieves a list of the current user's parties

        Query user's parties. By default, API will return a list of user's active parties.

        Args:
            namespace: Game namespace
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: createdAt (default), updatedAt
            status: User status to filter. supported status: INVITED,JOINED,CONNECTED,DISCONNECT
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/me/parties"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if status is not None:
            builder = builder.with_query_param("status", status)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartyQueryResponse.from_dict)


class AdminPartiesResource:
    """Admin parties endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def search(
        self,
        *,
        configuration_name: str | None = None,
        from_time: str | None = None,
        is_soft_deleted: str | None = None,
        joinability: str | None = None,
        key: str | None = None,
        leader_id: str | None = None,
        limit: int | None = None,
        member_id: str | None = None,
        member_status: str | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        party_id: str | None = None,
        to_time: str | None = None,
        value: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsPartyQueryResponse]:
        """Queries parties in the namespace

        Returns parties in the namespace matching the specified criteria. Use offset and limit parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PARTY [READ]

        Args:
            namespace: Game namespace
            configuration_name: Configuration template name
            from_time: Beginning of party creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
            is_soft_deleted: Game session is soft deleted. supported: TRUE, FALSE
            joinability: Game session joinability to filter. joinability types: OPEN,CLOSED,INVITE_ONLY,FRIENDS_OF_MEMBERS,FRIENDS_OF_LEADER,FRIENDS_OF_FRIENDS
            key: Attribute key
            leader_id: User ID of the party leader to filter by.
            limit: Number of results to return
            member_id: User ID of the party member to filter by.
            member_status: Member status to filter by.
            offset: Number of results to skip for pagination
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: createdAt (default), updatedAt
            party_id: Party ID to filter results by.
            to_time: End of party creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
            value: Attribute value
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/parties"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if configuration_name is not None:
            builder = builder.with_query_param("configurationName", configuration_name)
        if from_time is not None:
            builder = builder.with_query_param("fromTime", from_time)
        if is_soft_deleted is not None:
            builder = builder.with_query_param("isSoftDeleted", is_soft_deleted)
        if joinability is not None:
            builder = builder.with_query_param("joinability", joinability)
        if key is not None:
            builder = builder.with_query_param("key", key)
        if leader_id is not None:
            builder = builder.with_query_param("leaderID", leader_id)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if member_id is not None:
            builder = builder.with_query_param("memberID", member_id)
        if member_status is not None:
            builder = builder.with_query_param("memberStatus", member_status)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if party_id is not None:
            builder = builder.with_query_param("partyID", party_id)
        if to_time is not None:
            builder = builder.with_query_param("toTime", to_time)
        if value is not None:
            builder = builder.with_query_param("value", value)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsPartyQueryResponse.from_dict)

    async def bulk_delete(
        self,
        *,
        body: ApimodelsDeleteBulkPartySessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsDeleteBulkPartySessionsAPIResponse]:
        """Deletes parties in bulk

        Permanently removes multiple parties in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:PARTY [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/parties/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsDeleteBulkPartySessionsAPIResponse.from_dict)

    async def sync_native(
        self,
        *,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Syncs the user's active party session to the native platform

        Trigger user's active party session to native platform.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:NATIVE:SYNC [CREATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/users/{userId}/native-sync"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
