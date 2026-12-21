# HTTP and errors

## Calling services

Conventions for the generated service objects (see the README for a first call):

Create a service object from the SDK once and reuse it. Resources are
attributes; admin resources are under `admin`. Services are named after the
x-operationId service segment (`cloud_save`, `matchmaking`, `session_history`),
resource classes end in `Resource` (`UsersResource`, `AdminUsersResource`), and
the newest version of an operation or model has the plain name; an older live
version keeps a `_v{n}` suffix (`V{n}` for models). Operations the spec marks
deprecated are not generated:

```python
from accelbyte_sdk.services.iam import Iam
from accelbyte_sdk.services.iam.models import AccountCreateUserRequest

iam = Iam(sdk)

me = await iam.users.get_my()
bans = await iam.admin.users.list_bans(user_id="abc", active_only=True)
created = await iam.admin.users.create(
    body=AccountCreateUserRequest(
        auth_type="EMAILPASSWD",
        email_address="player@example.com",
        username="player_1",
        country="ID",
    )
)
```

- **Keyword-only arguments.** Path, query and form parameters are
  snake_case keyword arguments; required ones come first. `namespace`
  defaults to the configured namespace when an endpoint takes one.
- **Bodies.** Pass a JSON body as `body=`, either a model from
  `<service>.models` or a plain `dict` with the wire (camelCase) names.
- **Models.** Model attributes are snake_case (`created.ok.user_id`);
  they are converted to and from the wire names for you.
- **Results.** Every call returns `Result[T]`. HTTP error statuses come
  back as `result.err` with the AGS error code and message
  (`result.err.ags_code()`, `result.err.message()`); they are not raised.
- **Versions.** The latest version of an endpoint has the plain name.
  Older versions stay available with a suffix (`authenticate_with_link_v3`)
  and emit a `DeprecationWarning`.

A runnable end-to-end example lives in
[`services/iam/examples`](../services/iam/examples).

## Making HTTP requests

> **Note:** raw requests are advanced usage. Prefer the generated
> services (see [Calling services](#calling-services)) and use
> `sdk.raw()` only for endpoints no installed service covers. This
> section will move to a separate advanced-usage document.

`sdk.raw()` returns a fresh `HttpRequestBuilder`. It does not prepend
`base_url` or fill in `{namespace}`: pass an absolute URL and set path
parameters yourself.

`HttpRequestBuilder` runs the request pipeline: path and query
parameters, auth headers, SDK headers (`User-Agent`, `x-flight-id`,
`X-Amzn-Trace-Id`), GET caching, retry, and a single token refresh on
`401` for bearer requests. It returns a `Result` instead of raising:
any HTTP response, including `4xx`/`5xx`, is a successful `Result`
carrying the `HttpResponse`; `result.err` is set only when no response
was obtained (network failure, token refresh failure, ...).

```python
import asyncio
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache
from accelbyte_sdk.core.config import build_config_provider
from accelbyte_sdk.core.http.default_http_client import DefaultHttpClient
from accelbyte_sdk.core.http.http_request_builder import HttpRequestBuilder
from accelbyte_sdk.core.logging import ConsoleDebugger
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry


async def main() -> None:
    config = build_config_provider()
    # DefaultHttpClient keeps one connection pool; close it when done.
    async with DefaultHttpClient() as http:
        builder = HttpRequestBuilder(
            http_client=http,
            credential_manager=None,
            config=config,
            cache=InMemoryCache(),
            debugger=ConsoleDebugger(),
        )
        result = await (
            builder.post(f"{config.base_url()}/iam/v3/oauth/token")
            .with_basic_auth()
            .with_form_data({"grant_type": "client_credentials"})
            .with_retry(ExponentialRetry(max_attempts=3))
            .execute()
        )
    if result.is_ok():
        print(result.ok.status_code)
    else:
        print(result.err.kind(), result.err.message())


asyncio.run(main())
```

### Multipart uploads

`with_multipart_file(field, FilePart)` adds a file part (repeatable, a field name may repeat); `FilePart.from_bytes`, `from_path` and `from_stream` build the part and `from_path` / `from_stream` refuse input over the cap. Once a request has a file part, values from `with_form_data` are sent as text parts, the multipart body wins over a JSON body, and the `Content-Type` header with the boundary replaces any caller one. The body is assembled once per request, so every retry resends identical bytes. File bytes plus text values may not exceed 64 MiB unless `with_max_upload_bytes(n)` says otherwise; a larger upload fails with a `CONFIG_ERROR` result before any network call. Request logging shows multipart bodies as a size only.

### Retry semantics

Retry is on by default. Every request retries up to 3 times after the
first try with exponential backoff: 1 s base, multiplier 2.0, ±25%
jitter applied first and then capped at 30 s (a delay never exceeds the
cap). Tune it with `http_retry_max` (retries; `0` disables),
`http_retry_base_delay_ms`, `http_retry_max_delay_ms` and
`http_retry_jitter_factor`. `with_retry(...)` overrides it per request.

Retried: transport errors (connection failures, timeouts) and HTTP `500`,
`502`, `503`, `504`. Never retried: any `4xx` (including `429`), `501`,
and cancellation (`asyncio.CancelledError`, `KeyboardInterrupt`).

The method rule applies to every failure, transport errors included. Only
`GET`, `HEAD` and `OPTIONS` are retried by default. `PUT`, `DELETE`, `POST`
and `PATCH` are not, even when the connection was never established, because
AGS gives no idempotency guarantee for writes: the backend may have committed
the write before failing with a 5xx. If resending is known to be harmless (a
search `POST`, an idempotent `PUT`), opt in per request; `with_retry_non_idempotent()`
enables retry for all four methods:

```python
builder.post(url).with_retry_non_idempotent()
```

`LinearRetry` waits a fixed 1s by default.

`max_attempts` counts retries, not requests: `max_attempts=3` sends up
to four requests. The single resend after a `401` token refresh happens
under any policy, including `NoRetry`, and counts toward `max_attempts`. AGS does not send `Retry-After`,
so the SDK does not read it.
