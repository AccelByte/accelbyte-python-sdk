# Extending the SDK

## Customising dependencies

Pass your own implementation of any core interface (see
[Core interfaces](#core-interfaces)):

```python
from accelbyte_sdk.core.cache.in_memory_cache import InMemoryCache
from accelbyte_sdk.core.logging import ConsoleDebugger
from accelbyte_sdk.core.types import LogLevel

sdk = AccelByteSDK(
    debugger=ConsoleDebugger(LogLevel.DEBUG),  # default: ConsoleDebugger at WARN
    cache=InMemoryCache(),                     # default: NoOpCache (InMemoryCache if cache_enabled)
    token_storage=MyEncryptedStorage(),        # default: InMemoryTokenStorage
)
```

| Argument             | Default                    | Notes                                                          |
|----------------------|----------------------------|----------------------------------------------------------------|
| `config_provider`    | `build_config_provider()`  | When given, the connection keyword arguments are ignored.      |
| `debugger`           | `ConsoleDebugger(log_level)` | `log_level` option, `WARN` by default.                       |
| `http_client`        | `DefaultHttpClient`        | Always wrapped in `EventFiringHttpClient` for request logging. |
| `cache`              | `NoOpCache`                | `InMemoryCache` when `cache_enabled` (caches every GET); otherwise only `.with_cache(ttl)` requests, and only with a real cache. |
| `credential_manager` | `DefaultCredentialManager` | When given, `scheduler` and `token_storage` are ignored.       |
| `scheduler`          | `DefaultScheduler`         | Runs the proactive token refresh.                              |
| `token_storage`      | `InMemoryTokenStorage`     | Persists refresh tokens (process only by default); a durable one must encrypt them at rest. |
| `device_id_provider` | `DefaultDeviceIdProvider`  | Exposed as `sdk.device_id_provider`; used by device login.     |

Any other keyword argument goes to `build_config_provider()`, so
`environment="prod"`, `base_path="./config"` or a flat option such as
`timeout=30.0` work here too.

Each `AccelByteSDK` has its own credentials, connection pool and
registry, so several instances (for example one per game server
namespace) can live in one process.

## Service registry

`sdk.service_registry()` holds one lazily created instance per service
class. Factories must be synchronous; `get()` creates the instance on
first call and returns the same one afterwards, including to concurrent
callers.

```python
class MyService:
    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk


sdk.service_registry().register(MyService, lambda s: MyService(s))
service = await sdk.service_registry().get(MyService, sdk)
```

`get()` raises `KeyError` for a class that was never registered.

## Core interfaces

The core interfaces in `accelbyte_sdk.core.interfaces` (`HttpClient`,
`HttpRetry`, `CacheManager`, `TokenStorage`, `Debugger`,
`ConfigProvider`, ...) are `typing.Protocol`s. Any object with matching
methods can be passed in; subclassing is optional.

Subclassing is still recommended: methods added to an interface in later
releases ship with a default implementation, which you only inherit by
subclassing.

```python
from accelbyte_sdk.core import LogField
from accelbyte_sdk.core.interfaces import Debugger


class MyDebugger(Debugger):
    def trace(self, msg: str, *fields: LogField) -> None: ...
    def debug(self, msg: str, *fields: LogField) -> None: ...
    def info(self, msg: str, *fields: LogField) -> None: ...
    def warn(self, msg: str, *fields: LogField) -> None: ...
    def error(self, msg: str, *fields: LogField) -> None:
        print("ERROR", msg, fields)
```

Built-in implementations:

| Interface           | Implementations                                                   |
|---------------------|-------------------------------------------------------------------|
| `HttpClient`        | `DefaultHttpClient` (httpx), `EventFiringHttpClient` (logs calls) |
| `HttpRetry`         | `NoRetry`, `LinearRetry`, `ExponentialRetry`                      |
| `CacheManager`      | `NoOpCache`, `InMemoryCache`                                      |
| `Debugger`          | `ConsoleDebugger`, `NoOpDebugger`                                 |
| `Scheduler`         | `DefaultScheduler`                                                |
| `CredentialManager` | `DefaultCredentialManager`                                        |
| `TokenStorage`      | `InMemoryTokenStorage` (default), `NoOpTokenStorage`              |
| `DeviceIdProvider`  | `DefaultDeviceIdProvider`                                         |
| `WebSocketConnection` | `DefaultWebSocketConnection` (websockets)                       |
