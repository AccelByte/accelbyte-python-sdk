# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""
Example: IAM user lifecycle
===========================

Shows how to use the IAM service to:
  1. Log in as admin (client credentials)
  2. Create a new user
  3. Log in as that user (password grant)
  4. Fetch the user's own profile
  5. Log out
  6. Delete the user (admin cleanup)

How to run
----------
Fill in your credentials below (option A or B), then:

    python services/iam/examples/user_lifecycle.py


Option A: credentials inline in code (quickest for local dev)
--------------------------------------------------------------
Fill in the constants below; they are passed to InMemorySettings.


Option B: credentials from JSON files (recommended)
---------------------------------------------------
The SDK searches for these files in cwd then ~/.accelbyte/:

  accelbyte_sdk_config.json   base URL and namespace
  accelbyte_sdk_oauth.json    client ID and secret

accelbyte_sdk_config.json:
    {
      "default": {
        "base_url": "https://your-env.accelbyte.io",
        "namespace": "your-namespace"
      }
    }

accelbyte_sdk_oauth.json:
    {
      "default": {
        "client_id": "<admin-client-id>",
        "client_secret": "<admin-client-secret>"
      }
    }

When those files exist, just call AccelByteSDK() with no arguments.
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

# ---------------------------------------------------------------------------
# Configuration: fill these in (Option A)
# ---------------------------------------------------------------------------

BASE_URL = "https://your-env.accelbyte.io"
NAMESPACE = "your-namespace"
ADMIN_CLIENT_ID = "<admin-client-id>"
ADMIN_CLIENT_SECRET = "<admin-client-secret>"
USER_CLIENT_ID = "<user-client-id>"
USER_CLIENT_SECRET = ""  # public client, leave empty

# ---------------------------------------------------------------------------


def _make_sdk(client_id: str, client_secret: str) -> AccelByteSDK:
    # Option A: inline credentials. ConsoleDebugger(TRACE) prints every HTTP
    # request and response; use LogLevel.WARN to silence it.
    return AccelByteSDK(
        config_provider=InMemorySettings(
            base_url=BASE_URL,
            namespace=NAMESPACE,
            client_id=client_id,
            client_secret=client_secret,
        ),
        debugger=ConsoleDebugger(level=LogLevel.TRACE),
    )
    # Option B: let the SDK pick up accelbyte_sdk_config.json + accelbyte_sdk_oauth.json
    # return AccelByteSDK(debugger=ConsoleDebugger(level=LogLevel.TRACE))


def _token_data(token) -> TokenData:
    return TokenData(
        access_token=token.access_token,
        expires_in=token.expires_in or 3600,
        issued_at=datetime.now(tz=timezone.utc),
        refresh_token=token.refresh_token,
    )


async def main() -> None:
    async with _make_sdk(ADMIN_CLIENT_ID, ADMIN_CLIENT_SECRET) as admin_sdk, _make_sdk(
        USER_CLIENT_ID, USER_CLIENT_SECRET
    ) as user_sdk:
        admin_iam = Iam(admin_sdk)
        user_iam = Iam(user_sdk)

        # Step 1: admin logs in
        admin_token = await admin_iam.oauth2.grant_token(grant_type="client_credentials")
        assert admin_token.is_ok(), f"Admin login failed: {admin_token.err}"
        await admin_sdk.credentials.store_token(_token_data(admin_token.ok.ok))
        print("Admin logged in.")

        # Step 2: admin creates a new user
        suffix = uuid.uuid4().hex[:8]
        email = f"example-{suffix}@example.com"
        password = "Test1234!"

        created = await admin_iam.admin.users.create(
            body=AccountCreateUserRequest(
                auth_type="EMAILPASSWD",
                email_address=email,
                username=f"example_{suffix}",
                password=password,
                display_name="Example User",
                country="ID",
                date_of_birth="1990-01-01",
            )
        )
        assert created.is_ok(), f"User creation failed: {created.err}"
        user_id = created.ok.user_id
        print(f"Created user: {user_id} ({email})")

        try:
            # Step 3: new user logs in
            user_token = await user_iam.oauth2.grant_token(
                grant_type="password", username=email, password=password
            )
            assert user_token.is_ok(), f"User login failed: {user_token.err}"
            await user_sdk.credentials.store_token(_token_data(user_token.ok.ok))
            print("User logged in.")

            # Step 4: fetch own profile
            me = await user_iam.users.get_my()
            assert me.is_ok(), f"get_my failed: {me.err}"
            print(f"Profile: user_id={me.ok.user_id}, email={me.ok.email_address}")

            # Step 5: log out
            logout = await user_iam.oauth2.logout()
            assert logout.is_ok(), f"Logout failed: {logout.err}"
            print("User logged out.")

        finally:
            # Step 6: admin deletes the user (always runs even if steps above fail)
            deleted = await admin_iam.admin.users.delete(user_id=user_id)
            assert deleted.is_ok(), f"User deletion failed: {deleted.err}"
            print(f"Deleted user: {user_id}")


if __name__ == "__main__":
    asyncio.run(main())
