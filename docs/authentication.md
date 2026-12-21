# Authentication

## Manual refresh function

The quick start in the README logs in with the IAM wrapper. You can also set the refresh function yourself:

`AccelByteSDK` builds the configuration, credential manager, HTTP client,
cache and scheduler for you. Every argument is optional: settings missing
from the constructor are read from environment variables, CLI arguments
and JSON files (see [Configuration](configuration.md)). Services are plain
classes that take the SDK instance.

```python
import asyncio
from datetime import datetime, timezone
from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.core import TokenData
from accelbyte_sdk.services.iam import Iam


async def main() -> None:
    async with AccelByteSDK(
        base_url="https://demo.accelbyte.io",
        client_id="my-client-id",
        client_secret="my-client-secret",
        namespace="my-game",
    ) as sdk:
        iam = Iam(sdk)

        async def refresh(refresh_token: str | None) -> TokenData:
            # A client-credentials grant; ignores refresh_token.
            # The result is a 200/202 union: .ok holds the token, .accepted a login-queue ticket.
            token = (await iam.oauth2.grant_token(grant_type="client_credentials")).unwrap().ok
            assert token is not None
            return TokenData(
                access_token=token.access_token,
                expires_in=token.expires_in,
                issued_at=datetime.now(timezone.utc),
            )

        sdk.credentials.set_refresh_fn(refresh)

        result = await iam.admin.users.list_admins(limit=10)
        if result.is_ok():
            print(result.ok.data)
        else:
            print(result.err.kind(), result.err.message())


asyncio.run(main())
```

- **Refresh function.** The SDK does not log in by itself: set one with
  `sdk.credentials.set_refresh_fn()` before calling endpoints that need a
  bearer token. Without it, those calls fail with
  `ErrorKind.AUTH_ERROR`. See [Managing tokens](#managing-tokens) for
  what the function must do, or use the [login wrappers](#logging-in),
  which set it for you.
- **Closing.** Use `async with`, or call `await sdk.close()`. It stops
  the proactive token refresh and closes the HTTP connection pool and the
  scheduler, but only the ones the SDK created. Objects you passed in are
  left open for you to close.
- **Restoring a session.** `await AccelByteSDK.create(...)` constructs
  the SDK and then calls `credentials.restore()`. Restoring needs a
  refresh function and a durable `TokenStorage`, so `create()` only
  helps when you pass a `credential_manager=` already set up with both.
  With the default manager it restores nothing in a new process (the
  default storage is in memory), and you can call
  `await sdk.credentials.restore()` yourself after `set_refresh_fn()`.

## Logging in

The `accelbyte-py-sdk-wrappers` package logs in through the generated IAM
service, stores the token in `sdk.credentials` and installs the refresh
function for you:

```python
from accelbyte_sdk.wrappers import Wrappers

oauth2 = Wrappers(sdk).iam.oauth2

result = await oauth2.login_with_password("player@example.com", "secret")
if result.is_err():
    print(result.err.message())

# ... call services ...

await oauth2.logout()
```

| Method | Grant |
|--------|-------|
| `login_with_password(username, password)` | `password` |
| `login_client()` | `client_credentials`, with the configured client id and secret |
| `login_with_refresh_token(refresh_token)` | `refresh_token` |
| `login_with_stored_refresh_token()` | `refresh_token`, read from the SDK's token storage |
| `login_with_authorization_code(code, code_verifier=None, redirect_uri=None)` | `authorization_code` |
| `login_with_platform(platform_id, platform_token)` | platform token |
| `login_with_device_id()` | platform `device`, with the id from `sdk.device_id_provider` |
| `logout()` | logs out and revokes the refresh token |

- Logins call only the latest, non-deprecated IAM operations (v4) and
  return `Result[TokenData]`. The access token is validated (JWT) before
  it is stored; `Wrappers(sdk, jwt_validator=None)` turns that off. Every
  login takes `force=True` to skip the held-token shortcut.
- A `202` login-queue ticket is polled to the front and claimed when
  `accelbyte-py-sdk-service-loginqueue` is installed (progress goes to
  `on_queue_update`); without it the login fails with a `CONFIG_ERROR`.
- `login_client()` renews by running the client-credentials grant again.
  The other logins renew with the refresh token. They install no refresh
  function when the response has no refresh token. A refresh token that
  IAM rejects with `400` or `401` raises `RefreshTokenRejected`, which ends
  the session (see [Rejected refresh tokens](#rejected-refresh-tokens)).
- `logout()` always returns `Ok` and always clears the local token, even
  when IAM fails. It stops refreshes that are scheduled or already
  running, logs out, then revokes the refresh and access tokens.
- Concurrent logins with the same identity share one request; a different
  identity waits for the running one. Await `logout()` before logging in
  again.
- `login_with_device_id()` returns `device id unavailable` when the
  provider returns no id. `AccelByteSDK` uses `DefaultDeviceIdProvider`
  unless you pass `device_id_provider=`: it reads or creates
  `~/.accelbyte/device_id` (an HMAC of the MAC address, else a random id).

## Managing tokens

`DefaultCredentialManager` holds the current access token for bearer
requests. You supply a refresh function that obtains a new `TokenData`;
it receives the current refresh token, or `None` when a fresh grant
(client credentials, password, ...) is needed. The manager refreshes
proactively at 80% of the token lifetime, backs off on repeated
failures, and refreshes once more when a bearer request gets a `401`.

```python
from accelbyte_sdk.core.auth.default_credential_manager import DefaultCredentialManager
from accelbyte_sdk.core.auth.noop_token_storage import NoOpTokenStorage
from accelbyte_sdk.core.logging import ConsoleDebugger
from accelbyte_sdk.core.scheduling.default_scheduler import DefaultScheduler
from accelbyte_sdk.core.types.token_data import TokenData


async def refresh(refresh_token: str | None) -> TokenData:
    ...  # call the IAM token endpoint and build a TokenData;
         # raise RefreshTokenRejected on a 400/401 (see below)


async def create_credentials() -> DefaultCredentialManager:
    credentials = DefaultCredentialManager(
        token_storage=NoOpTokenStorage(),
        scheduler=DefaultScheduler(),
        debugger=ConsoleDebugger(),
    )
    credentials.set_refresh_fn(refresh)
    await credentials.restore()  # reuse a persisted refresh token, if any
    return credentials
```

Pass `credentials` as `credential_manager=` to `HttpRequestBuilder` (or
to `AccelByteSDK`, which otherwise creates one as `sdk.credentials`) and
call `.with_bearer_token()` on requests that need it. Register
`add_token_listener()` to observe token changes.

Refresh tokens are persisted through `TokenStorage`. The default,
`InMemoryTokenStorage`, keeps them for the process only; `NoOpTokenStorage`
keeps nothing. The SDK hands `save()` the refresh token XOR-ed with the
device id and Base64-encoded, which is obfuscation, not encryption: a
durable implementation must encrypt it at rest.

### Rejected refresh tokens

IAM rotates the refresh token on every refresh and rejects the old one
immediately. Your refresh function must tell a dead token apart from a
transient failure:

- **`400` or `401` from the refresh grant**: raise
  `RefreshTokenRejected` (from `accelbyte_sdk.core.auth.errors`). The
  manager stops retrying, clears the session, deletes the persisted
  refresh token and notifies listeners with `None`. The next
  `get_valid_token()` calls your refresh function with `None`, so a
  client-credentials app can recover on its own; a user session needs to
  log in again.
- **Anything else** (timeouts, `429`, `5xx`): raise any other exception.
  The manager retries with backoff.

If a refresh succeeds on IAM but the response is lost, the retry sends
the old token, gets a `401`, and ends the session through the same path.

IAM does not arbitrate concurrent refreshes. Within one process the
manager serialises them; if several processes share one persisted
refresh token, serialise refreshes across them yourself (for example
with a distributed lock).
