# Configuration

`build_config_provider()` resolves settings from four layers, highest
precedence first:

1. **CLI arguments** in the form `-AB<field>=<value>`, e.g. `-ABbaseUrl=https://demo.accelbyte.io`
2. **Environment variables**
3. **Keyword arguments** passed to the builder (or to `AccelByteSDK`)
4. **JSON files** (`accelbyte_sdk_config.json` and `accelbyte_sdk_oauth.json`)

Environment variables and CLI arguments therefore override values passed
in code. They cover every setting except `service_urls`: the identity
fields in the table below plus the tuning options, as `AB_<KEY>` (for
example `AB_HTTP_TIMEOUT_SECS`) and `-AB<key in camelCase>` (for example
`-ABlogLevel=debug`).

```python
from accelbyte_sdk.core.config import build_config_provider

config = build_config_provider()
print(config.base_url(), config.namespace())
```

Required fields: `base_url` and `client_id`; a missing one raises
`AccelByteError` with `ErrorKind.CONFIG_ERROR`. `client_secret` may be
empty (public client). Unknown keys are ignored.

`base_url` and every `service_urls` override must be `https` (`wss` for
WebSocket). A plain `http` or `ws` URL is a `ConfigError` for any host,
localhost included; the only plain `ws` target is the AMS watchdog
(see [WebSocket services](websockets.md)).

| Field                 | Environment variable     | CLI argument             |
|-----------------------|--------------------------|--------------------------|
| `base_url`            | `AB_BASE_URL`            | `-ABbaseUrl=`            |
| `client_id`           | `AB_CLIENT_ID`           | `-ABclientId=`           |
| `client_secret`       | `AB_CLIENT_SECRET`       | `-ABclientSecret=`       |
| `namespace`           | `AB_NAMESPACE`           | `-ABnamespace=`          |
| `publisher_namespace` | `AB_PUBLISHER_NAMESPACE` | `-ABpublisherNamespace=` |
| `redirect_uri`        | `AB_REDIRECT_URI`        | `-ABredirectUri=`        |
| `app_name`            | `AB_APP_NAME`            | `-ABappName=`            |
| `app_version`         | `AB_APP_VERSION`         | `-ABappVersion=`         |
| `game_client_version` | `AB_GAME_CLIENT_VERSION` | `-ABgameClientVersion=`  |
| `environment`         | `AB_ENVIRONMENT`         | `-ABenvironment=`        |

## JSON files

The files are looked up in the current working directory, then in
`~/.accelbyte/`. Pass `base_path=...` to look in one directory instead.
Each file holds a `default` section plus optional per-environment
sections; the active section is merged over `default`. It is named by
`AB_ENVIRONMENT` / `-ABenvironment=`, else the `environment` keyword
argument (`set_environment()` switches it later). Top-level keys outside
a section are part of the base.

```json
{
  "default": {
    "base_url": "https://demo.accelbyte.io",
    "namespace": "my-game",
    "log_level": "info"
  },
  "prod": {
    "base_url": "https://prod.accelbyte.io"
  }
}
```

Keep `client_id` and `client_secret` in `accelbyte_sdk_oauth.json`
(or in environment variables) so they can be excluded from version control.

## Tuning options

Tuning values are exposed as a typed, immutable `SdkOptions` through
`config.options()`. Set them with flat keys in JSON or keyword arguments
(`timeout`, `retry_max`, `cache_enabled`, `log_level`, `trace_id_enabled`,
...), or pass a complete `SdkOptions`:

```python
from accelbyte_sdk.core import HttpOptions, SdkOptions
from accelbyte_sdk.core.config import InMemorySettings

config = InMemorySettings(
    base_url="https://demo.accelbyte.io",
    client_id="my-client-id",
    client_secret="my-client-secret",
    namespace="my-game",
    options=SdkOptions(http=HttpOptions(timeout=30.0)),
)
```

Flat keys and `options=` cannot be combined.

`AccelByteSDK` applies `http.timeout` and `http.connect_timeout` (the
default `DefaultHttpClient`), the `logging` group (debugger level, HTTP
and WebSocket body logging, extra redacted keys), `cache`, `token_refresh`
and `ws`. `HttpRequestBuilder` applies `retry`, `trace_id_enabled`,
`trace_id_version` and `flight_id`; `with_timeout(seconds)` overrides
`http.timeout` per request. A debugger, cache or credential manager you
pass in takes precedence over the matching options.
