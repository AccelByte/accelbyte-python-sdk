# AccelByte Python SDK v2

Async Python SDK for AccelByte Gaming Services.

> **Status:** The core layer (configuration, logging, HTTP pipeline, retry, caching,
> scheduling, token management), the wrappers and the generated services listed in
> [Architecture](docs/architecture.md) are available.

## What this is

The SDK is split into separately installable packages that share the
`accelbyte_sdk` import namespace:

- `accelbyte-py-sdk-core` (`core/`): `AccelByteSDK` and the core layer. No service code.
- `accelbyte-py-sdk-service-<svc>` (no hyphens inside `<svc>`, e.g. `cloudsave`) (`services/<svc>/`): one generated package per AGS service, depends on core.
- `accelbyte-py-sdk-wrappers` (`wrappers/`): handwritten helpers above the services (login and logout, managed WebSocket services).

Core runs on its own; a service needs core. No core or service code
depends on the wrappers. Service code is generated; do not edit it by hand.

## Requirements

- Python 3.10+
- [httpx](https://www.python-httpx.org/) 0.27+
- [websockets](https://websockets.readthedocs.io/) 14+

## Install

Install the wrappers and the services you use. Core comes with them, and the wrappers also bring the IAM and Basic services.

```bash
pip install accelbyte-py-sdk-wrappers accelbyte-py-sdk-service-lobby
```

With [uv](https://docs.astral.sh/uv/), inside a project:

```bash
uv add accelbyte-py-sdk-wrappers accelbyte-py-sdk-service-lobby
```

Without the wrappers, install a service on its own, for example `accelbyte-py-sdk-service-iam`.

> Still on a 0.x release? 0.x is no longer maintained. Pin `accelbyte-py-sdk-core<1` so that
> your install does not pick up version 1.

To work from a checkout of this repository instead:

```bash
pip install -e "core[dev]" -e services/iam -e services/lobby -e wrappers
```

Add any other service the same way (`-e services/<svc>`).

## Quick start

### Create the SDK

Every argument is optional: settings missing from the constructor are
read from environment variables, CLI arguments and JSON files (see
[Configuration](docs/configuration.md)). Use `async with`, or call
`await sdk.close()`.

```python
from accelbyte_sdk import AccelByteSDK

async with AccelByteSDK(
    base_url="https://demo.accelbyte.io",
    client_id="my-client-id",
    client_secret="my-client-secret",
    namespace="my-game",
) as sdk:
    ...
```

### Log in

The SDK does not log in by itself. The IAM wrapper logs in, stores the
token in `sdk.credentials` and installs the refresh function:

```python
from accelbyte_sdk.wrappers import Wrappers

oauth2 = Wrappers(sdk).iam.oauth2

result = await oauth2.login_with_password("player@example.com", "secret")
if result.is_err():
    print(result.err.message())

# ... call services ...

await oauth2.logout()
```

Also `login_client()`, `login_with_refresh_token()`, `login_with_authorization_code()`,
`login_with_platform()` and `login_with_device_id()`. See
[Authentication](docs/authentication.md).

### Call a service

Create a service object from the SDK once and reuse it. Every call returns
`Result[T]`; HTTP error statuses come back as `result.err`, not raised.

```python
from accelbyte_sdk.services.iam import Iam

iam = Iam(sdk)
result = await iam.admin.users.list_admins(limit=10)
if result.is_ok():
    print(result.ok.data)
else:
    print(result.err.kind(), result.err.message())
```

## Examples

- [`services/iam/examples`](services/iam/examples): runnable user lifecycle example.
- [`services/lobby/examples`](services/lobby/examples): runnable Lobby friend-request flow.

## Where to read next

- [docs/configuration.md](docs/configuration.md): config layers, env vars, JSON files, tuning options.
- [docs/authentication.md](docs/authentication.md): login flows, refresh function, token storage, rejected refresh tokens.
- [docs/http-and-errors.md](docs/http-and-errors.md): service call conventions, raw HTTP pipeline, retry semantics.
- [docs/websockets.md](docs/websockets.md): WebSocket services (Lobby, Chat, DSHub, Watchdog) and managed services.
- [docs/extending.md](docs/extending.md): custom dependencies, core interfaces, service registry.
- [docs/architecture.md](docs/architecture.md): packages, development layout, codegen detail.

## Build and test

```bash
pip install -e "core[dev]" -e services/iam -e services/lobby -e wrappers
pytest
```

There are no live tests here; see [docs/architecture.md](docs/architecture.md#development-and-testing).

## Codegen

Service packages are generated from the AGS OpenAPI and WebSocket specs;
regenerate instead of editing. Details in
[docs/architecture.md](docs/architecture.md#codegen).

## Contributing

Regenerate service code rather than editing it; keep handwritten changes in
`core/` and `wrappers/`, and run `pytest` before submitting.

## License

Copyright (c) 2026 AccelByte, Inc. Licensed under the MIT License. See [LICENSE.md](LICENSE.md).
