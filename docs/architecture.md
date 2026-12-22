# Architecture

## Packages

The SDK is split into separately installable packages that share the
`accelbyte_sdk` import namespace:

| Package              | Folder          | Import path                  | Contents                                  |
|----------------------|-----------------|------------------------------|-------------------------------------------|
| `accelbyte-py-sdk-core` | `core/`         | `accelbyte_sdk`, `accelbyte_sdk.core` | `AccelByteSDK` and the core layer. No service code. |
| `accelbyte-py-sdk-service-<svc>` | `services/<svc>/` | `accelbyte_sdk.services.<svc>` | Generated service, depends on core. `<svc>` is one of `achievement`, `ams`, `basic`, `challenge`, `chat`, `cloud_save`, `csm`, `dshub`, `game_telemetry`, `gdpr`, `group`, `iam`, `inventory`, `leaderboard`, `legal`, `lobby`, `login_queue`, `matchmaking`, `platform`, `reporting`, `season_pass`, `session`, `session_history`, `social`, `ugc`, `watchdog`. In the package name `<svc>` has no hyphens or underscores, for example `cloudsave`, `gametelemetry`, `loginqueue`, `seasonpass`, `sessionhistory`. |
| `accelbyte-py-sdk-wrappers` | `wrappers/` | `accelbyte_sdk.wrappers` | Handwritten helpers above the services (login and logout, managed WebSocket services). Depends on core, IAM and Basic; the managed WebSocket services need the matching service (extras `lobby`, `chat`, `dshub`, `watchdog`). |

Core runs on its own; a service needs core. No core or service code
depends on the wrappers. Service code is generated
from the OpenAPI specs; do not edit it by hand (see
[Codegen](#codegen)).

## Development and testing

The root `pyproject.toml` only configures pytest: it puts every package's
`src/` on the path and runs the tests of the packages listed in `testpaths` (core, iam, lobby, group,
chat and wrappers). There are no live tests here; to try the SDK against a real
environment run an example (credentials stay in your own files, never in the repo):

```bash
python services/iam/examples/user_lifecycle.py
python services/lobby/examples/lobby_friend_request.py
```

## Codegen

Service packages are generated from the AGS OpenAPI and WebSocket specs by
AccelByte; do not edit them by hand. Generated files carry the
`# Code generated. DO NOT EDIT.` header. Files without that header, and
everything outside `services/<svc>/src/accelbyte_sdk/services/<svc>/`
(`pyproject.toml`, `tests/`, `examples/`), are never touched by generation.
