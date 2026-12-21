# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""
Example: Lobby friend request
=============================

Shows how to use the Lobby WebSocket service to:
  1. Log in as admin and create User A and User B (IAM)
  2. Log both users in and connect them to Lobby
  3. User A sends a friend request to User B
  4. User B receives the requestFriendsNotif
  5. Admin deletes both users

How to run
----------
Fill in your credentials below, then:

    python services/lobby/examples/lobby_friend_request.py

Needs accelbyte-py-sdk-core, accelbyte-py-sdk-service-iam and accelbyte-py-sdk-service-lobby installed.
"""

import asyncio
import uuid
from datetime import datetime, timezone

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core.config.in_memory_settings import InMemorySettings
from accelbyte_sdk.core.logging.console_debugger import ConsoleDebugger
from accelbyte_sdk.core.types.enums import LogLevel
from accelbyte_sdk.core.types.token_data import TokenData
from accelbyte_sdk.services.iam import Iam
from accelbyte_sdk.services.iam.models import AccountCreateUserRequest
from accelbyte_sdk.services.lobby import LobbyWs, RequestFriendsNotif

# ---------------------------------------------------------------------------
# Configuration: fill these in
# ---------------------------------------------------------------------------

BASE_URL = "https://your-env.accelbyte.io"
NAMESPACE = "your-namespace"
ADMIN_CLIENT_ID = "<admin-client-id>"
ADMIN_CLIENT_SECRET = "<admin-client-secret>"
USER_CLIENT_ID = "<user-client-id>"
USER_CLIENT_SECRET = ""  # public client, leave empty

PASSWORD = "Test1234!"

# ---------------------------------------------------------------------------


def _make_sdk(client_id: str, client_secret: str) -> AccelByteSDK:
    # ConsoleDebugger(TRACE) prints every HTTP request and WebSocket frame
    # (tokens redacted); use LogLevel.WARN to silence it.
    return AccelByteSDK(
        config_provider=InMemorySettings(
            base_url=BASE_URL,
            namespace=NAMESPACE,
            client_id=client_id,
            client_secret=client_secret,
        ),
        debugger=ConsoleDebugger(level=LogLevel.TRACE),
    )


def _token_data(token) -> TokenData:
    return TokenData(
        access_token=token.access_token,
        expires_in=token.expires_in or 3600,
        issued_at=datetime.now(tz=timezone.utc),
        refresh_token=token.refresh_token,
    )


async def _create_user(admin_iam: Iam) -> tuple[str, str]:
    suffix = uuid.uuid4().hex[:8]
    email = f"sdklobbytest-{suffix}@example.com"
    created = await admin_iam.admin.users.create(
        body=AccountCreateUserRequest(
            auth_type="EMAILPASSWD",
            email_address=email,
            username=f"sdklobbytest_{suffix}",
            password=PASSWORD,
            display_name="Lobby Example User",
            country="ID",
            date_of_birth="1990-01-01",
        )
    )
    assert created.is_ok(), f"User creation failed: {created.err}"
    return email, created.ok.user_id


async def _login(sdk: AccelByteSDK, email: str) -> None:
    token = await Iam(sdk).oauth2.grant_token(
        grant_type="password", username=email, password=PASSWORD
    )
    assert token.is_ok(), f"User login failed: {token.err}"
    await sdk.credentials.store_token(_token_data(token.ok.ok))


async def main() -> None:
    async with _make_sdk(ADMIN_CLIENT_ID, ADMIN_CLIENT_SECRET) as admin_sdk, _make_sdk(
        USER_CLIENT_ID, USER_CLIENT_SECRET
    ) as sdk_a, _make_sdk(USER_CLIENT_ID, USER_CLIENT_SECRET) as sdk_b:
        admin_iam = Iam(admin_sdk)

        # Step 1: admin logs in and creates both users
        admin_token = await admin_iam.oauth2.grant_token(grant_type="client_credentials")
        assert admin_token.is_ok(), f"Admin login failed: {admin_token.err}"
        await admin_sdk.credentials.store_token(_token_data(admin_token.ok.ok))

        user_ids: list[str] = []
        try:
            email_a, user_id_a = await _create_user(admin_iam)
            user_ids.append(user_id_a)
            email_b, user_id_b = await _create_user(admin_iam)
            user_ids.append(user_id_b)
            print(f"Created User A {user_id_a} and User B {user_id_b}")

            # Step 2: both users log in and connect to Lobby
            await _login(sdk_a, email_a)
            await _login(sdk_b, email_b)

            async with LobbyWs(sdk_a) as lobby_a, LobbyWs(sdk_b) as lobby_b:
                await lobby_a.connect()
                await lobby_b.connect()

                # Step 4 (subscribe first): User B listens for friend requests
                notified = asyncio.Event()

                async def on_friend_request(notif: RequestFriendsNotif) -> None:
                    print(f"[User B] received requestFriendsNotif: {notif}")
                    notified.set()

                lobby_b.on_request_friends_notif(on_friend_request)

                # Step 3: User A sends a friend request to User B
                result = await lobby_a.request_friends(user_id_b)
                assert result.is_ok(), f"requestFriends failed: {result.err}"
                print(f"[User A] requestFriendsResponse code={result.ok.code}")

                await asyncio.wait_for(notified.wait(), timeout=10)
                print("All steps passed.")

        finally:
            # Step 5: admin deletes the users (always runs)
            for user_id in user_ids:
                deleted = await admin_iam.admin.users.delete(user_id=user_id)
                assert deleted.is_ok(), f"User deletion failed: {deleted.err}"
                print(f"Deleted user: {user_id}")


if __name__ == "__main__":
    asyncio.run(main())
