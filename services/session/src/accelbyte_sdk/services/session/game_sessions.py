# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsCreateGameSessionRequest,
    ApimodelsDeleteBulkGameSessionRequest,
    ApimodelsDeleteBulkGameSessionsAPIResponse,
    ApimodelsGameSessionQueryResponse,
    ApimodelsGameSessionResponse,
    ApimodelsGetPasswordResponse,
    ApimodelsJoinByCodeRequest,
    ApimodelsJoinSessionRequest,
    ApimodelsNativeSessionPagingResponse,
    ApimodelsPromoteLeaderRequest,
    ApimodelsServerSecret,
    ApimodelsSessionInviteRequest,
    ApimodelsSetDSReadyRequest,
    ApimodelsUpdateGameSessionBackfillRequest,
    ApimodelsUpdateGamesessionDSInformationRequest,
    ApimodelsUpdateGameSessionMemberStatusResponse,
    ApimodelsUpdateGameSessionRequest,
    ApimodelsUpdatePasswordRequest,
    ModelsMemberActiveSession,
    ModelsRequestReconcileMaxActiveSession,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class GameSessionsResource:
    """Public game-sessions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: ApimodelsCreateGameSessionRequest | dict[str, Any],
        resolve_max_active_session: bool | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Creates a game session

        Create a game session.
        Session configuration 'name' is mandatory, the service takes the following values from the session template if not provided in the request:
        - type
        - joinability
        - autoJoin. If enabled (set to true), players provided in the request will automatically joined the initial game session creation. Game session will not send any invite and players dont need to act upon it.
        - minPlayers
        - maxPlayers
        - inviteTimeout
        - inactiveTimeout
        - attributes
        - dsSource
        - tieTeamsSessionLifetime
        - matchPool
        - clientVersion
        - deployment
        - serverName
        - textChat
        - autoJoin
        - requestedRegions
        - preferredClaimKeys
        - fallbackClaimKeys
        - customURLGRPC

        When the tieTeamsSessionLifetime is true, the lifetime of any partyId inside the teams attribute ties to the game session.
        Only applies when the teams partyId is a game session.

        Session has 2 fields for user status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, so we encourage relying on 'statusV2' for the more current statuses.
        User statuses:
        1. INVITED: by default, to join a session (except session with OPEN joinability or if session configuration has 'autoJoin' sets to True) a user will receive an invite. The invitee will have the chance to respond within 'inviteTimeout' which you can configure through session configuration.
        2. TIMEOUT: when the service invites a user to a session, the user receives a notification. Unless 'disableResendInvite' sets to True in the session configuration, the user will also receive invite reminder every 30s until they respond to the invite.
        3. REJECTED: when a user rejects an invite. To rejoin an INVITE_ONLY session, they will need to be re-invited and accept the invite.
        4. JOINED: there are few ways of a user to join a session, by invite, direct join (depends on session joinability) or join by code. upon invite, once a user accepts an invite, their status changes to JOINED.
        5. LEFT: user can leave a session. in case of party, a user can only be in 1 party at a time. therefore when they decide to create or join another party, they will be automatically removed from their initial party and their status will be changed to LEFT.
        6. KICKED: only party leader can kick a member.
        7. DISCONNECTED: if user still have reserved seat in the session and they disconnect lobby websocket, their status in the session will be changed to DISCONNECTED and field the previousStatus field contains the member's status before they disconnected. the user will be given chance to reconnect within 'inactiveTimeout' which you can configure through session configuration.
        8. CONNECTED: when a user reconnect their lobby websocket, their status will change from DISCONNECTED to CONNECTED, only if they previously JOINED session. if they were on INVITED state before the disconnect happened, the user's status will return back to INVITED after they reconnect.
        9. DROPPED: when 'inactiveTimeout' is due and user never re-establish their websocket connection, we will drop them from the session.
        10. TERMINATED: only applies to game session. If a game session (match) is ended, DS will end/delete the session and we will mark all remaining users' status to be TERMINATED.
        11. CANCELLED: when a session joinability changes to CLOSED, any remaining invites will be canceled.

        User is considered as active if they're present in the session, which their status either CONNECTED or JOINED.
        User has a reserved seat in the session if their status either INVITED, JOINED, CONNECTED, DISCONNECTED. When user's' status change to other than these mentioned statuses, we will release the seat for other players to occupy.

        Managing the relation between session and lobby websocket connection:
        - Session relies on lobby to consider player's connection health to our backend. therefore a disruption to lobby websocket will be reflected in the user's status in all of their session(s).
        - If user still have a reserved seat in the session and they disconnect lobby websocket, their status in session(s) will be changed to DISCONNECTED and field the previousStatus field contains the member's status before they disconnected. This The previousStatus field tracks the member's status before disconnect; it clears once they reconnect.
        - If the disconnected user is the leader of the session they're disconnected from, we will wait until 'leaderElectionGracePeriod' is due, to promote the next oldest member as the new leader of the session. You can configure 'leaderElectionGracePeriod' through session configuration.
        - The user will be given chance to reconnect within 'inactiveTimeout' which you can configure through session configuration. If until 'inactiveTimeout' is due and the user doesn't reconnect their websocket, they will be removed from session and their status will change to DROPPED. If the dropped user was the leader of the session, we will promote the next oldest member as leader.
        - By default, we will update user's status to what it was before disconnect, when the user reconnects lobby websocket, unless 'manualRejoin' sets to True in the session configuration. When 'manualRejoin' is enabled, after lobby websocket reconnect, the game client will need to manually invoke join session again to rejoin the session.
        - If the user was on INVITED state before the disconnect happened, the user's status will return back to INVITED after they reconnect.

        When the session type is a DS, a DS creation request will be sent if number of active players reaches session's minPlayers.
        Session service has several DSInformation status to track DS request to DS providers:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers therefore DS has not yet requested.
        - REQUESTED: DS is being requested to DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, if you delete the game session, the DS request will be canceled.
        - ENDED: when a game session (match) has finished and DS has done its job, it will terminate itself.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, so we encourage relying on 'statusV2' for the more current statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request will be put in queue if they dont have available buffers, and DSMC will let the service knows when they finished spinning it up. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' only applicable for DSMC.

        By default, DS requests are sent to DSMC, but if dsSource is set to 'AMS':
        - A DS will be requested from AMS instead of DSMC.
        - The server will be chosen based on a set of claim keys, in order of preference, to match with fleets.
        - The claim key list is built build from the preferredClaimKeys, fallbackClaimKeys, and clientVersion as follows:
        [preferredClaimKeys.., clientVersion, fallbackClaimKeys...]
        - ttlHours is how long the session will active, only non persistent can use this, max value is 168 hours
        for session override, refer to the session customization documentation.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [CREATE]

        Args:
            namespace: Game namespace
            resolve_max_active_session: If true, instead of returning an error when the initial members with status 'JOINED' (AutoJoin) have reached the active session limit, this operation returns success, and those members will become 'INVITED'
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesession"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        if resolve_max_active_session is not None:
            builder = builder.with_query_param(
                "resolveMaxActiveSession", resolve_max_active_session
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def list_filtered(
        self,
        *,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionQueryResponse]:
        """Queries game sessions using attribute filters

        Query game sessions.

        By default, the service returns a list of available game sessions (joinability: open).
        Session service tracks DS requests to DS providers using these DSInformation status values:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers, so the service has not yet requested a DS.
        - REQUESTED: the service is requesting a DS from DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, deleting the game session cancels the DS request.
        - ENDED: when a game session (match) has finished and DS has done its job, it shuts itself down.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request is queued when no buffers are available, and DSMC notifies the service when the DS is ready. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' values apply only to DSMC.

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionQueryResponse.from_dict)

    async def join_by_code(
        self,
        *,
        body: ApimodelsJoinByCodeRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Joins a game session using an invite code

        Join a session by code. The user can join a session as long as the code is valid

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/join/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def get_pod(
        self,
        *,
        pod_name: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Retrieves a game session by server pod name

        Retrieves game session details by pod name.
        Session service tracks DS requests to DS providers using these DSInformation status values:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers, so the service has not yet requested a DS.
        - REQUESTED: the service is requesting a DS from DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, deleting the game session cancels the DS request.
        - ENDED: when a game session (match) has finished and DS has done its job, it shuts itself down.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request is queued when no buffers are available, and DSMC notifies the service when the DS is ready. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' values apply only to DSMC.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [READ]

        Args:
            namespace: Game namespace
            pod_name: Name of the dedicated server pod.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/servers/{podName}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("podName", pod_name)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def get(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Retrieves a game session

        Get game session detail.
        Session will only be accessible from active players in the session, and client with the permission, except when joinability is OPEN.
        Session service tracks DS requests to DS providers using these DSInformation status values:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers, so the service has not yet requested a DS.
        - REQUESTED: the service is requesting a DS from DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, deleting the game session cancels the DS request.
        - ENDED: when a game session (match) has finished and DS has done its job, it shuts itself down.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request is queued when no buffers are available, and DSMC notifies the service when the DS is ready. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' values apply only to DSMC.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [READ]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def set(
        self,
        *,
        session_id: str,
        body: ApimodelsUpdateGameSessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Updates a game session

        Updates a game session, this operation overwrites stored game session data.
        To update only specified fields, please use the Patch Game Session operation:
        method : PATCH
        - ttlHours is how long the session remains active, only non persistent can use this, max value is 168 hours
        To update DS attributes (clientVersion, deployment, requestedRegions) these take effect only before any DS request; otherwise the service ignores them.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def delete(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes a game session

        Permanently removes the specified game session.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [DELETE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update(
        self,
        *,
        session_id: str,
        body: ApimodelsUpdateGameSessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Applies partial field updates to the specified game session

        Update specified fields from game session data.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def update_backfill(
        self,
        *,
        session_id: str,
        body: ApimodelsUpdateGameSessionBackfillRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Updates the backfill ticket ID for a game session

        Update game session backfill ticket id. Will override game session backfill ticket based on given request parameter

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/backfill"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def generate_code(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Generates an invite code for a game session

        Generate a new code for the game session. Only leader can generate a code.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def revoke_code(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Revokes the game session invite code

        Revoke code of the game session. Only leader can revoke a code.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/code"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def invite(
        self,
        *,
        session_id: str,
        body: ApimodelsSessionInviteRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Invites a user to a game session

        Invite a user to a game session.
        platformID represents the native platform of the invitee. returns the corresponding native platform user ID.
        supported platforms:
        - STEAM
        - XBOX
        - PSN
        Metadata is optional parameter sent with the invitation notification but not permanently stored in the game session.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [CREATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/invite"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def join(
        self,
        *,
        session_id: str,
        body: ApimodelsJoinSessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Joins a game session

        Adds the current user to the specified game session.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [CREATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/join"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def set_leader(
        self,
        *,
        session_id: str,
        body: ApimodelsPromoteLeaderRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionResponse]:
        """Promotes a member to game session leader

        Promote game session member to become the new game session leader.

        Supported callers:
        - User (game session member) who is the current leader of the game session
        - Game Client
        - Dedicated Server (DS)

        Promotes the leader candidate meeting the following criteria:
        - Leader candidate is a member of the game session
        - Leader candidate has a 'CONNECTED' or 'JOINED' status
        - If the leader candidate is the current leader, then no promotion occurs

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/leader"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionResponse.from_dict)

    async def leave(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Leaves a game session

        Removes the current user from the specified game session.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/leave"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def kick(
        self,
        *,
        member_id: str,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Kicks a member from a game session (leader only)

        Kick member from a game session, only leader can kick member.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [DELETE]

        Args:
            member_id: User ID of the member to kick.
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/members/{memberId}/kick"
            )
            .with_bearer_token()
            .with_path_param("memberId", member_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_password(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsGetPasswordResponse]:
        """Get password of a password-protected game session.

        Get the plaintext password of a PASSWORD_PROTECTED game session. Only active members of the session may call this endpoint.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [READ]

        Args:
            namespace: Namespace
            session_id: session ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGetPasswordResponse.from_dict)

    async def update_password(
        self,
        *,
        session_id: str,
        body: ApimodelsUpdatePasswordRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Update password of a password-protected game session.

        Update the password of a PASSWORD_PROTECTED game session. Only the session leader may call this endpoint.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Namespace
            session_id: session ID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/password"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def reject_invitation(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Rejects a game session invitation

        Reject a game session invitation.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/reject"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_dedicated_server_secret(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsServerSecret]:
        """Retrieves the server secret for a game session

        Returns the session secret for use by the game client
        constraints
        - EnableSecret = true
        - Type = 'DS'
        - the service returns a secret only if enableSecret is true and type is DS

        if enableSecret = false
        - the service returns an empty secret as 200 OK

        Expected caller of this API
        - Game Client to get server secret

        In the Response you will get following:
        200 OK returns the secret string.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:SECRET [READ]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/secret"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsServerSecret.from_dict)

    async def cancel_invitation(
        self,
        *,
        session_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Cancels a game session invitation

        Cancel a game session invitation.

        Required permission: NAMESPACE:{namespace}:SESSION:GAME:PLAYER [DELETE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/gamesessions/{sessionId}/users/{userId}/cancel"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list_my(
        self,
        *,
        order: str | None = None,
        order_by: str | None = None,
        status: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionQueryResponse]:
        """Retrieves a list of the current user's game sessions

        Query user's game sessions.
        By default, the API returns a list of the user's active game sessions (INVITED,JOINED,CONNECTED).

        Session service tracks DS requests to DS providers using these DSInformation status values:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers, so the service has not yet requested a DS.
        - REQUESTED: the service is requesting a DS from DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, if you delete the game session, the service cancels the DS request.
        - ENDED: when a game session (match) has finished and DS has done its job, it will terminate itself.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request will be put in queue if they dont have available buffers, and DSMC will let the service knows when they finished spinning it up. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' only applicable for DSMC.

        Args:
            namespace: Game namespace
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: createdAt (default), updatedAt
            status: Game session status to filter. supported status: INVITED,JOINED,CONNECTED
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/users/me/gamesessions"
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
        return parse(response.ok, ApimodelsGameSessionQueryResponse.from_dict)


class AdminGameSessionsResource:
    """Admin game-sessions endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_active(
        self,
        *,
        name: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[ModelsMemberActiveSession]:
        """Retrieves the active session for a member in a configuration

        Returns the active session for the specified user in the given configuration template.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [READ]

        Args:
            name: Name of the configuration template.
            namespace: Game namespace
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations/{name}/memberactivesession/{userId}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ModelsMemberActiveSession.from_dict)

    async def reconcile_active_count(
        self,
        *,
        name: str,
        body: ModelsRequestReconcileMaxActiveSession | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Reconciles the max active session count for a configuration template

        Reconciles the max active session count for the given configuration template.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [UPDATE]

        Args:
            name: Name of the configuration template to reconcile.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations/{name}/reconcile"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def list(
        self,
        *,
        configuration_name: str | None = None,
        ds_pod_name: str | None = None,
        from_time: str | None = None,
        game_mode: str | None = None,
        is_persistent: str | None = None,
        is_soft_deleted: str | None = None,
        joinability: str | None = None,
        limit: int | None = None,
        match_pool: str | None = None,
        member_id: str | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        session_id: str | None = None,
        status: str | None = None,
        status_v2: str | None = None,
        to_time: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionQueryResponse]:
        """Lists all game sessions in the namespace

        Returns all game sessions in the namespace. Supports filtering by configuration, status, joinability, and member. Use offset and limit parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [READ]

        Args:
            namespace: Game namespace
            configuration_name: Configuration template name
            ds_pod_name: Pod name of a dedicated server
            from_time: Beginning of game session creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
            game_mode: Game mode to filter results by.
            is_persistent: Game session is Persistent. supported: TRUE, FALSE
            is_soft_deleted: Game session is soft deleted. supported: TRUE, FALSE
            joinability: Game session joinability to filter. joinability types: OPEN,CLOSED,INVITE_ONLY,FRIENDS_OF_MEMBERS,FRIENDS_OF_LEADER,FRIENDS_OF_FRIENDS
            limit: Number of results to return
            match_pool: Matchmaking pool
            member_id: Member user ID
            offset: Number of results to skip for pagination
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: createdAt (default), updatedAt
            session_id: Game session ID
            status: Game session status to filter. supported status: NEED_TO_REQUEST,REQUESTED,AVAILABLE,FAILED_TO_REQUEST,DS_ERROR,PREPARING
            status_v2: Game session status to filter. supported status: NEED_TO_REQUEST,REQUESTED,AVAILABLE,FAILED_TO_REQUEST,UNKNOWN,ENDED,DS_ERROR,PREPARING,DS_CANCELLED
            to_time: End of game session creation time range in RFC 3339 format e.g. 2022-10-21T07:20:50Z
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if configuration_name is not None:
            builder = builder.with_query_param("configurationName", configuration_name)
        if ds_pod_name is not None:
            builder = builder.with_query_param("dsPodName", ds_pod_name)
        if from_time is not None:
            builder = builder.with_query_param("fromTime", from_time)
        if game_mode is not None:
            builder = builder.with_query_param("gameMode", game_mode)
        if is_persistent is not None:
            builder = builder.with_query_param("isPersistent", is_persistent)
        if is_soft_deleted is not None:
            builder = builder.with_query_param("isSoftDeleted", is_soft_deleted)
        if joinability is not None:
            builder = builder.with_query_param("joinability", joinability)
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if match_pool is not None:
            builder = builder.with_query_param("matchPool", match_pool)
        if member_id is not None:
            builder = builder.with_query_param("memberID", member_id)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        if session_id is not None:
            builder = builder.with_query_param("sessionID", session_id)
        if status is not None:
            builder = builder.with_query_param("status", status)
        if status_v2 is not None:
            builder = builder.with_query_param("statusV2", status_v2)
        if to_time is not None:
            builder = builder.with_query_param("toTime", to_time)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionQueryResponse.from_dict)

    async def list_filtered(
        self,
        *,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsGameSessionQueryResponse]:
        """Queries game sessions using attribute filters

        Query game sessions by admin.

        By default, the service returns a list of available game sessions (joinability: open).
        Session service tracks DS requests to DS providers using these DSInformation status values:
        - NEED_TO_REQUEST: number of active players hasn't reached session's minPlayers, so the service has not yet requested a DS.
        - REQUESTED: the service is requesting a DS from DSMC.
        - PREPARING: DS needs to call manual set ready for the game session
        - AVAILABLE: DS is ready to use. The DSMC status for this DS is either READY/BUSY.
        - FAILED_TO_REQUEST: DSMC fails to spin up a DS for session.
        - DS_ERROR: DS provider fails to spin up the DS or the DS itself becomes unreachable
        - DS_CANCELLED: when DSMC is preparing the DS, DSMC will give a temporary DS. In this phase, deleting the game session cancels the DS request.
        - ENDED: when a game session (match) has finished and DS has done its job, it shuts itself down.
        - UNKNOWN: if any unknown DS status is detected.
        DSInformation has 2 fields for DS status: 'status' and 'statusV2'. The 'status' is there for backward-compatibility, therefore we encourage to just rely on 'statusV2' for the more updated statuses.
        DS Source can be DSMC, AMS or custom. In DSMC, a DS request is queued when no buffers are available, and DSMC notifies the service when the DS is ready. While AMS doesn't have a concept of queue. Therefore some 'DSInformation.statusV2' values apply only to DSMC.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [READ]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsGameSessionQueryResponse.from_dict)

    async def bulk_delete(
        self,
        *,
        body: ApimodelsDeleteBulkGameSessionRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsDeleteBulkGameSessionsAPIResponse]:
        """Deletes game sessions in bulk

        Permanently removes multiple game sessions in a single request.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [DELETE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions/bulk"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsDeleteBulkGameSessionsAPIResponse.from_dict)

    async def set_dedicated_server_ready(
        self,
        *,
        session_id: str,
        body: ApimodelsSetDSReadyRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Sets the DS as ready to accept connections

        When ds_manual_set_ready is true in the session template, the DS must call this operation to notify game clients that it accepts connections.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions/{sessionId}/ds"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_dedicated_server(
        self,
        *,
        session_id: str,
        body: ApimodelsUpdateGamesessionDSInformationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[None]:
        """Updates DS information for a game session asynchronous process

        Updates DS information for a game session. Used in the custom DS asynchronous flow and called after the service receives a response from the async RPC.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions/{sessionId}/dsinformation"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def kick(
        self,
        *,
        member_id: str,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Kicks a member from a game session

        Kick member from a game session.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [DELETE]

        Args:
            member_id: User ID of the member to kick.
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions/{sessionId}/members/{memberId}/kick"
            )
            .with_bearer_token()
            .with_path_param("memberId", member_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def update_member(
        self,
        *,
        member_id: str,
        session_id: str,
        status_type: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsUpdateGameSessionMemberStatusResponse]:
        """Updates the status of a game session member

        Update a game session member status.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:GAME [UPDATE]

        Args:
            member_id: User ID of the game session member.
            namespace: Game namespace
            session_id: Game session ID.
            status_type: Member status to set. Valid values: INVITED, REJECTED, JOINED, LEFT. Lowercase values are automatically converted to uppercase.
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/gamesessions/{sessionId}/members/{memberId}/status/{statusType}"
            )
            .with_bearer_token()
            .with_path_param("memberId", member_id)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("statusType", status_type)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, ApimodelsUpdateGameSessionMemberStatusResponse.from_dict
        )

    async def list_native(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        order: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsNativeSessionPagingResponse]:
        """Lists native sessions in the namespace

        Returns native platform sessions in the namespace. Use offset and limit parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:NATIVE [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            offset: Number of results to skip for pagination
            order: Order of the result by createdAt. Supported: desc (default), asc
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/native-sessions"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsNativeSessionPagingResponse.from_dict)
