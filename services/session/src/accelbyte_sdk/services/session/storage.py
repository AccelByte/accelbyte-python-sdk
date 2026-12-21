# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class StorageResource:
    """Public storage endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_party(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves the party session storage data

        Read Party Session Storage by partyID (with reserved and member).
        Contains 'reserved' when Update Insert Party Session Reserved Storage User.
        Contains 'member' when Update Insert Party Session Storage User.
        Party Storage example:
        ```
        {
        'reserved': {
        'userID1': {'key': 'value'},
        'userID2': {'key': 'value'},
        ...
        },
        'member': {
        'userID1': {'key': 'value'},
        'userID2': {'key': 'value'},
        ...
        }
        }
        ```

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [READ]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/storage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert_party(
        self,
        *,
        party_id: str,
        user_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates or inserts party session storage data for the specified user

        Update Insert Party Session Storage User. User can only update or insert their own party storage (non-immutable).
        can store generic json
        example json can store :
        ```
        {
        'key': 'value',
        'number': 123,
        }
        ```
        The service stores the data in the 'member' storage field
        example stored data :
        ```
        {
        'member': {
        'userID1': {'key': 'value'},
        'userID2': {'key': 'value'},
        ...
        }
        }
        ```

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/storage/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert_party_reserved(
        self,
        *,
        party_id: str,
        user_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates or inserts reserved party session storage data for the specified user

        **For Internal Use Only**
        Update Insert Party Session Reserved Storage User. User can only update or insert their own reserve storage (non-immutable).
        can store generic json
        example json can store :
        ```
        {
        'key': 'value',
        'number': 123,
        }
        ```
        The service stores the data in the 'reserved' storage field
        example stored data :
        ```
        {
        'reserved': {
        'userID1': {'key': 'value'},
        'userID2': {'key': 'value'},
        ...
        }
        }
        ```

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [UPDATE]

        Args:
            namespace: Game namespace
            party_id: Unique identifier of the party, in UUID format.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/parties/{partyId}/storage/users/{userId}/reserved"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert_leader_v1(
        self,
        *,
        session_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates or inserts session storage data for the session leader

        Update Insert Session Storage Leader. only Leader can update or insert user session storage data Leader.
        can store generic json
        example json can store :
        {
        'leader': {
        'leader': 1
        },
        'data': 123
        }
        game Admin can update or insert session storage
        Session Storage feature only available for Gamesession

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Game namespace
            session_id: Unique identifier of the game session, in UUID format.
        """
        warnings.warn(
            "upsert_leader_v1 is deprecated: use upsert_leader() instead. This is API v1, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/sessions/{sessionId}/storage/leader"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert(
        self,
        *,
        session_id: str,
        user_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Updates or inserts session storage data for the specified user

        Update Insert Session Storage User. user can only update or insert user session storage data itself.
        can store generic json
        example json can store :
        {
        'storage': {
        'storage': 1
        },
        'data': 123
        }
        game Admin can update or insert session storage
        Session Storage feature only available for Gamesession

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Game namespace
            session_id: Unique identifier of the game session, in UUID format.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v1/public/namespaces/{namespace}/sessions/{sessionId}/storage/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_leader(
        self,
        *,
        session_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Replace entire Session Storage Leader.

        Replace entire Session Storage Leader with the request body. No merging is performed.

                                Leader (regular token): Only the session leader can replace leader storage. Complete replacement.
                                Game Admin (client token): Can replace leader storage. Complete replacement.

                                PUT semantics: The request body completely replaces the existing storage, no partial updates.
                                Leader storage is separate from per-user storage and identified by session context, not userID.
                                Example request:
                                {
                                        &#34;gameState&#34;: {&#34;round&#34;: &#34;2&#34;},
                                        &#34;difficulty&#34;: &#34;hard&#34;
                                }

                                Session Storage feature only available for Gamesession.

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Namespace
            session_id: sessionID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v2/public/namespaces/{namespace}/sessions/{sessionId}/storage/leader"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert_leader(
        self,
        *,
        session_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Update partial Session Storage Leader.

        Update partial Session Storage Leader. Performs selective merge with existing leader storage data.

                                Leader (regular token): Only the session leader can update leader storage. Merges patch with existing data, nil values delete keys.
                                Game Admin (client token): Can update leader storage. Merges patch with existing data, nil values delete keys.

                                Deep merge: Nested objects are recursively merged, not replaced. Absent keys in patch are preserved in storage.
                                Leader storage is separate from per-user storage and identified by session context, not userID.
                                Example patch:
                                {
                                        &#34;gameState&#34;: {&#34;round&#34;: &#34;2&#34;},
                                        &#34;difficulty&#34;: null
                                }

                                Session Storage feature only available for Gamesession.

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Namespace
            session_id: sessionID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v2/public/namespaces/{namespace}/sessions/{sessionId}/storage/leader"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def update_user(
        self,
        *,
        session_id: str,
        user_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Replace entire Session Storage User.

        Replace entire Session Storage User with the request body. No merging is performed.

                                User (regular token): Can only replace own user session storage. Complete replacement.
                                Game Admin (client token): Can replace any user&#39;s session storage. Complete replacement.

                                PUT semantics: The request body completely replaces the existing storage, no partial updates.
                                Example request:
                                {
                                        &#34;weapon&#34;: &#34;sword&#34;,
                                        &#34;armor&#34;: &#34;leather&#34;
                                }

                                Session Storage feature only available for Gamesession.

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Namespace
            session_id: sessionID
            user_id: userID
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v2/public/namespaces/{namespace}/sessions/{sessionId}/storage/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def upsert_user(
        self,
        *,
        session_id: str,
        user_id: str,
        body: dict[str, Any],
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Update partial Session Storage User.

        Update partial Session Storage User. Performs selective merge with existing storage data.

                                User (regular token): Can only update own user session storage. Merges patch with existing data, nil values delete keys.
                                Game Admin (client token): Can update any user&#39;s session storage. Merges patch with existing data, nil values delete keys.

                                Deep merge: Nested objects are recursively merged, not replaced. Absent keys in patch are preserved in storage.
                                Example patch:
                                {
                                        &#34;weapon&#34;: &#34;sword&#34;,
                                        &#34;level&#34;: null
                                }

                                Session Storage feature only available for Gamesession.

        Required permission: NAMESPACE:{namespace}:SESSION:STORAGE [CREATE]

        Args:
            namespace: Namespace
            session_id: sessionID
            user_id: userID
        """
        builder = (
            self._sdk.raw()
            .patch(
                self._sdk.config.base_url()
                + "/session/v2/public/namespaces/{namespace}/sessions/{sessionId}/storage/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("userId", user_id)
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)


class AdminStorageResource:
    """Admin storage endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_party(
        self,
        *,
        party_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves party session storage

        Read Party Session Storage by partyID
        Party Storage example:
        ```
        {
        'reserved': {
        'userID1': {'key': 'value'},
        'userID2': {'key': 'value'},
        ...
        }
        }
        ```

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:STORAGE [READ]

        Args:
            namespace: Game namespace
            party_id: Party ID of the party to retrieve storage for.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/parties/{partyId}/storage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("partyId", party_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def get(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves session storage for a game session

        Read Session Storage by sessionID
                                Session Storage feature only available for Gamesession

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:STORAGE [READ]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/sessions/{sessionId}/storage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)

    async def delete(
        self,
        *,
        session_id: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes session storage for a game session

        Delete Session Storage By sessionID
                                Session Storage feature only available for Gamesession

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:STORAGE [DELETE]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/sessions/{sessionId}/storage"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_user(
        self,
        *,
        session_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[dict[str, Any]]:
        """Retrieves session storage for a user

        Read Session Storage by sessionID and userID
                                Session Storage feature only available for Gamesession

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:STORAGE [READ]

        Args:
            namespace: Game namespace
            session_id: Game session ID.
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/sessions/{sessionId}/storage/users/{userId}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("sessionId", session_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, lambda d: d)
