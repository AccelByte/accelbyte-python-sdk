# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from __future__ import annotations

import asyncio
import base64
import hashlib
import json
import mimetypes
import time
import urllib.parse
import uuid
from typing import Any
from accelbyte_sdk.core.interfaces.http_client import HttpClient
from accelbyte_sdk.core.interfaces.credential_manager import CredentialManager
from accelbyte_sdk.core.interfaces.config_provider import ConfigProvider
from accelbyte_sdk.core.interfaces.cache_manager import CacheManager
from accelbyte_sdk.core.interfaces.debugger import Debugger
from accelbyte_sdk.core.interfaces.http_retry import HttpRetry
from accelbyte_sdk.core.retry._classification import may_retry_method
from accelbyte_sdk.core.retry.exponential_retry import ExponentialRetry
from accelbyte_sdk.core.retry.no_retry import NoRetry
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext, RequestInfo
from accelbyte_sdk.core.types.file_part import DEFAULT_MAX_UPLOAD_BYTES, FilePart
from accelbyte_sdk.core.types.http_request import HttpRequest
from accelbyte_sdk.core.types.http_response import HttpResponse
from accelbyte_sdk.core.types.result import Result
from accelbyte_sdk.core.types.namespace_header import NamespaceHeader
from accelbyte_sdk.core.types.flight_id_header import FlightIdHeader
from accelbyte_sdk.core.config.service_urls import apply_service_url
from accelbyte_sdk.core.version import user_agent


# Used when http_enable_cache is on and the response names no max-age.
_DEFAULT_CACHE_TTL = 60.0

# Multipart: fixed cost counted toward the cap per part (headers, boundary), and a part count limit.
_PART_OVERHEAD = 200
_MAX_PARTS = 10_000


def _part_cost(name: str, file_name: str = "", content_type: str = "") -> int:
    return len(name.encode("utf-8")) + len(file_name.encode("utf-8")) + len(content_type) + _PART_OVERHEAD


def _cache_control(resp: HttpResponse) -> tuple[bool, float | None]:
    """(storable, max-age seconds or None) from the response Cache-Control header."""
    for name, values in resp.headers.items():
        if name.lower() != "cache-control":
            continue
        for directive in ",".join(values).split(","):
            token = directive.strip().lower()
            if token in ("no-store", "no-cache", "private"):
                return False, None
            if token.startswith("max-age="):
                try:
                    return True, float(token[len("max-age="):])
                except ValueError:
                    pass
    return True, None


def _has_header(headers: dict[str, str], name: str) -> bool:
    return any(k.lower() == name for k in headers)


def _new_trace_id(version: str) -> str:
    """``Root=<version>-<8 hex epoch secs>-<24 hex random>``, lowercase."""
    return f"Root={version}-{int(time.time()):08x}-{uuid.uuid4().hex[:24]}"


def _config_error(message: str) -> Result[HttpResponse]:
    return Result.failure(ErrorContext(kind=ErrorKind.CONFIG_ERROR, message=message))


def _format_param(value: Any) -> str:
    """The one place a path, query or form value becomes wire text.

    New value types get their wire format here, not in generated code.
    """
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple)):
        return ",".join(_format_param(item) for item in value)
    return str(value)


def _strip_ctl(value: str) -> str:
    return value.replace("\r", "").replace("\n", "").replace("\0", "")


def _quote_name(value: str) -> str:
    return _strip_ctl(value).replace("\\", "\\\\").replace('"', '\\"')


def _encode_multipart(
    boundary: str, fields: list[tuple[str, str]], files: list[tuple[str, FilePart]],
) -> bytes:
    """Text parts first in insertion order, then file parts in order."""
    out = bytearray()
    for name, value in fields:
        out += f'--{boundary}\r\nContent-Disposition: form-data; name="{_quote_name(name)}"\r\n\r\n'.encode("utf-8")
        out += value.encode("utf-8") + b"\r\n"
    for name, file in files:
        file_name = file.file_name or name
        ctype = (_strip_ctl(file.content_type) if file.content_type else "") \
            or mimetypes.guess_type(_strip_ctl(file_name))[0] or "application/octet-stream"
        out += (
            f'--{boundary}\r\nContent-Disposition: form-data; name="{_quote_name(name)}"; '
            f'filename="{_quote_name(file_name)}"\r\nContent-Type: {ctype}\r\n\r\n'
        ).encode("utf-8")
        out += file.data + b"\r\n"
    out += f"--{boundary}--\r\n".encode("ascii")
    return bytes(out)


def _serialize_response(r: HttpResponse) -> bytes:
    meta = json.dumps({"status_code": r.status_code, "headers": r.headers}).encode("utf-8")
    return meta + b"\n" + r.body


def _deserialize_response(data: bytes) -> HttpResponse:
    newline_pos = data.index(b"\n")
    meta = json.loads(data[:newline_pos].decode("utf-8"))
    body = data[newline_pos + 1:]
    return HttpResponse(status_code=meta["status_code"], headers=meta["headers"], body=body)


class HttpRequestBuilder:
    def __init__(
        self,
        http_client: HttpClient,
        credential_manager: CredentialManager | None,
        config: ConfigProvider | None,
        cache: CacheManager,
        debugger: Debugger,
        namespace_header: NamespaceHeader | None = None,
        flight_id_header: FlightIdHeader | None = None,
        retry: HttpRetry | None = None,
    ) -> None:
        self._namespace_header = namespace_header
        self._flight_id_header = flight_id_header
        self._http_client = http_client
        self._credential_manager = credential_manager
        self._config = config
        self._cache = cache
        self._debugger = debugger
        self._method: str = "GET"
        self._url: str = ""
        self._path_params: dict[str, str] = {}
        self._query_params: list[tuple[str, str]] = []
        self._headers: dict[str, str] = {}
        self._body: bytes | None = None
        self._use_bearer: bool = False
        self._use_basic: bool = False
        # An instance-level policy replaces the default built from the settings; per-request with_retry() replaces either.
        self._retry_policy: HttpRetry = retry if retry is not None else self._default_retry(config)
        self._retry_non_idempotent: bool = False
        self._cache_ttl: float | None = None
        self._no_cache: bool = False
        self._timeout: float | None = None
        # First param set to None; execute() fails with it instead of sending.
        self._param_error: str | None = None
        # Multipart: with at least one file part, form fields become text parts and the body is assembled in execute().
        self._form_fields: list[tuple[str, str]] = []
        self._file_parts: list[tuple[str, FilePart]] = []
        self._max_upload_bytes: int = DEFAULT_MAX_UPLOAD_BYTES

    @staticmethod
    def _default_retry(config: ConfigProvider | None) -> HttpRetry:
        """Retry is on by default; NoRetry only when http_retry_max is 0."""
        if config is None:
            return ExponentialRetry()
        retry = config.options().retry
        if retry.max <= 0:
            return NoRetry()
        return ExponentialRetry.from_options(retry)

    def _clone(self) -> "HttpRequestBuilder":
        b = HttpRequestBuilder(
            self._http_client, self._credential_manager,
            self._config, self._cache, self._debugger, self._namespace_header,
            flight_id_header=self._flight_id_header,
        )
        b._method = self._method
        b._url = self._url
        b._path_params = dict(self._path_params)
        b._query_params = list(self._query_params)
        b._headers = dict(self._headers)
        b._body = self._body
        b._use_bearer = self._use_bearer
        b._use_basic = self._use_basic
        b._retry_policy = self._retry_policy
        b._retry_non_idempotent = self._retry_non_idempotent
        b._cache_ttl = self._cache_ttl
        b._no_cache = self._no_cache
        b._timeout = self._timeout
        b._param_error = self._param_error
        b._form_fields = list(self._form_fields)
        b._file_parts = list(self._file_parts)
        b._max_upload_bytes = self._max_upload_bytes
        return b

    def get(self, url: str) -> "HttpRequestBuilder":
        b = self._clone(); b._method = "GET"; b._url = url; return b

    def post(self, url: str) -> "HttpRequestBuilder":
        b = self._clone(); b._method = "POST"; b._url = url; return b

    def put(self, url: str) -> "HttpRequestBuilder":
        b = self._clone(); b._method = "PUT"; b._url = url; return b

    def patch(self, url: str) -> "HttpRequestBuilder":
        b = self._clone(); b._method = "PATCH"; b._url = url; return b

    def delete(self, url: str) -> "HttpRequestBuilder":
        b = self._clone(); b._method = "DELETE"; b._url = url; return b

    # Path, query and form params take the raw value: the builder alone rejects None
    # and formats the value (see _format_param). Callers must not pre-convert —
    # str(None) is "None" and would slip past the None check.

    def with_path_param(self, key: str, value: Any) -> "HttpRequestBuilder":
        b = self._clone()
        if b._check_param("path", key, value):
            b._path_params[key] = _format_param(value)
        return b

    def with_query_param(self, key: str, value: Any) -> "HttpRequestBuilder":
        b = self._clone()
        if b._check_param("query", key, value):
            b._query_params.append((key, _format_param(value)))
        return b

    def _check_param(self, kind: str, key: str, value: Any) -> bool:
        if value is not None:
            return True
        if self._param_error is None:
            self._param_error = f"required {kind} param '{key}' is None"
        return False

    def with_header(self, key: str, value: str) -> "HttpRequestBuilder":
        b = self._clone(); b._headers[key] = value; return b

    def with_bearer_token(self) -> "HttpRequestBuilder":
        b = self._clone(); b._use_bearer = True; return b

    def with_basic_auth(self) -> "HttpRequestBuilder":
        b = self._clone(); b._use_basic = True; return b

    def with_json_body(self, obj: object) -> "HttpRequestBuilder":
        b = self._clone()
        b._body = json.dumps(obj).encode("utf-8")
        b._headers["Content-Type"] = "application/json"
        return b

    def with_form_data(self, data: dict[str, Any]) -> "HttpRequestBuilder":
        """Form body from raw values. Leave optional values out rather than passing None."""
        b = self._clone()
        fields = [(k, _format_param(v)) for k, v in data.items() if b._check_param("form", k, v)]
        b._form_fields = fields
        try:
            b._body = urllib.parse.urlencode(fields).encode("utf-8")
        except UnicodeError as e:
            b._body = None
            if b._param_error is None:
                b._param_error = f"form data is not valid UTF-8 (lone surrogate?): {e}"
        b._headers["Content-Type"] = "application/x-www-form-urlencoded"
        return b

    def with_multipart_file(self, field_name: str, file: FilePart) -> "HttpRequestBuilder":
        """Add a file part; repeatable, order kept, a field name may repeat.

        With at least one file part the request is multipart/form-data: values from
        with_form_data become text parts and the multipart body wins over a JSON body.
        The body is built once per execute(), so every retry resends identical bytes, and
        the Content-Type header (boundary included) replaces any caller one.
        """
        b = self._clone()
        error = None
        if not isinstance(field_name, str) or not field_name:
            error = "multipart field name must be a non-empty str"
        elif not isinstance(file, FilePart):
            error = f"multipart file '{field_name}' must be a FilePart"
        elif not isinstance(file.data, (bytes, bytearray)):
            error = f"multipart file '{field_name}' data must be bytes or bytearray"
        elif not (file.file_name is None or isinstance(file.file_name, str)) \
                or not (file.content_type is None or isinstance(file.content_type, str)):
            error = f"multipart file '{field_name}' file_name and content_type must be str or None"
        if error is not None:
            if b._param_error is None:
                b._param_error = error
            return b
        b._file_parts.append((field_name, file))
        return b

    def with_max_upload_bytes(self, n: int) -> "HttpRequestBuilder":
        """Cap on a multipart request (default 64 MiB): file bytes, UTF-8 text values, and per part
        the field name, file name and content type lengths plus 200 bytes of overhead. More than
        10,000 parts is rejected. The request is held in memory about 2-3 times (parts, body, copy)."""
        if n <= 0:
            raise ValueError("max upload bytes must be greater than 0")
        b = self._clone(); b._max_upload_bytes = n; return b

    def with_retry(self, policy: HttpRetry | None = None) -> "HttpRequestBuilder":
        """Set the retry policy; ``None`` uses the configured ``http_retry_*`` settings.

        Retry is on by default (see ``http_retry_*``); this overrides it per request.
        4xx (incl. 429) and 501 are never retried. 500/502/503/504 and transport errors
        are retried for GET/HEAD/OPTIONS only; with_retry_non_idempotent() opts this request in
        to PUT, DELETE, POST and PATCH. The gate holds for every policy.
        """
        if policy is None:
            policy = self._default_retry(self._config)
        b = self._clone(); b._retry_policy = policy; return b

    def with_retry_non_idempotent(self) -> "HttpRequestBuilder":
        """Opt this one request in to retrying PUT, DELETE, POST and PATCH.

        AGS has no idempotency guarantee for writes and no idempotency key, so use it only when
        resending is known to be harmless. The retry loop enforces the gate for every policy
        (instance-wide, per request or custom): without this, a write is sent once.
        """
        b = self._clone(); b._retry_non_idempotent = True; return b

    def with_cache(self, ttl: float) -> "HttpRequestBuilder":
        b = self._clone(); b._cache_ttl = ttl; return b

    def without_cache(self) -> "HttpRequestBuilder":
        """Opt this request out of the HTTP cache entirely: no lookup, no store, and a write
        does not clear it. Use for data that must be fresh (revocation list, roles, JWKS)
        even with ``http_enable_cache`` on; ``with_cache(0)`` is not a substitute."""
        b = self._clone(); b._no_cache = True; return b

    def with_timeout(self, seconds: float) -> "HttpRequestBuilder":
        """Total timeout for this request; overrides ``http_timeout_secs``."""
        b = self._clone(); b._timeout = seconds; return b

    def _service_url(self, url: str) -> str:
        """Apply a ``service_urls`` override: it replaces ``<base_url>/<service>`` for that service."""
        if self._config is None:
            return url
        return apply_service_url(self._config, url)

    def _resolved_url(self) -> str:
        url = self._url
        for k, v in self._path_params.items():
            url = url.replace(f"{{{k}}}", urllib.parse.quote(v, safe=""))
        if self._query_params:
            url += "?" + urllib.parse.urlencode(self._query_params)
        return self._service_url(url)

    def request_info(self) -> RequestInfo:
        """Method and resolved URL of this request, for error contexts."""
        return RequestInfo(method=self._method, url=self._resolved_url())

    async def execute(self) -> Result[HttpResponse]:
        if self._param_error is not None:
            return _config_error(self._param_error)
        url = self._resolved_url()

        headers = dict(self._headers)
        body = self._body
        if self._file_parts:
            if len(self._form_fields) + len(self._file_parts) > _MAX_PARTS:
                return _config_error(f"multipart request exceeds {_MAX_PARTS} parts")
            try:
                total = sum(len(f.data) + _part_cost(n, f.file_name or "", f.content_type or "")
                            for n, f in self._file_parts) \
                    + sum(len(v.encode("utf-8", "strict")) + _part_cost(n) for n, v in self._form_fields)
                if total > self._max_upload_bytes:
                    return _config_error(f"upload exceeds the limit of {self._max_upload_bytes} bytes")
                boundary = "----AccelByteSdk" + uuid.uuid4().hex
                body = _encode_multipart(boundary, self._form_fields, self._file_parts)
            except UnicodeError as e:
                return _config_error(f"multipart text is not valid UTF-8 (lone surrogate?): {e}")
            for k in [k for k in headers if k.lower() == "content-type"]:
                del headers[k]
            headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"

        # Bodiless write: the specs consume application/json and some gateways answer 406
        # without it. Only a default; a caller header or a later pre-send hook still wins.
        if body is None and self._method in ("POST", "PUT", "PATCH") \
                and not _has_header(headers, "content-type"):
            headers["Content-Type"] = "application/json"

        # 1. Resolve auth lazily (must happen before cache key computation).
        # A missing auth dependency is a wiring bug: fail instead of sending unauthenticated.
        if self._use_bearer and self._use_basic:
            return _config_error("with_bearer_token() and with_basic_auth() are mutually exclusive")
        if self._use_bearer and self._credential_manager is None:
            return _config_error("with_bearer_token() requires a CredentialManager")
        if self._use_basic and self._config is None:
            return _config_error("with_basic_auth() requires a ConfigProvider")

        if self._use_bearer and self._credential_manager is not None:
            token_result = await self._credential_manager.get_valid_token()
            if token_result.is_err():
                return Result.failure(token_result.err)  # type: ignore[arg-type]
            headers["Authorization"] = f"Bearer {token_result.ok}"
        elif self._use_basic and self._config is not None:
            raw = f"{self._config.client_id()}:{self._config.client_secret()}"
            encoded = base64.b64encode(raw.encode("utf-8")).decode("ascii")
            headers["Authorization"] = f"Basic {encoded}"

        # 2. Cache lookup (GET only) — key includes auth identity to prevent cross-caller leakage
        # http_enable_cache turns caching on for every GET; with_cache(ttl) sets an explicit TTL.
        auto_cache = (not self._no_cache and self._cache_ttl is None
                      and self._config is not None and self._config.options().cache.enabled)
        cache_ttl = None if self._no_cache else (_DEFAULT_CACHE_TTL if auto_cache else self._cache_ttl)
        cache_key = url
        if "Authorization" in headers:
            auth_hash = hashlib.sha256(headers["Authorization"].encode()).hexdigest()
            cache_key = f"{url}|{auth_hash}"
        if self._method == "GET" and cache_ttl is not None:
            cached = await self._cache.get(cache_key)
            if cached is not None:
                return Result.success(_deserialize_response(cached))

        # 3. Mandatory headers (after auth, before send). A caller-set User-Agent is preserved.
        if not any(k.lower() == "user-agent" for k in headers):
            headers["User-Agent"] = user_agent(self._config.app_name() if self._config is not None else None)
        timeout = self._timeout
        if self._config is not None:
            options = self._config.options()
            if timeout is None:
                timeout = options.http.timeout
            # Runtime value (set_flight_id) wins over the configured flight_id; a caller header still wins over both.
            runtime_flight = self._flight_id_header.get() if self._flight_id_header is not None else None
            flight_id = runtime_flight or options.flight_id
            if flight_id and not _has_header(headers, "x-flight-id"):
                headers["x-flight-id"] = flight_id
            if not _has_header(headers, "namespace"):
                runtime_ns = self._namespace_header.get() if self._namespace_header is not None else None
                configured_ns = self._config.namespace()
                namespace = runtime_ns or (configured_ns if isinstance(configured_ns, str) else None)
                if namespace:
                    headers["Namespace"] = namespace
            if options.trace_id_enabled and not _has_header(headers, "x-amzn-trace-id"):
                # Once per request, before the retry loop: retries share the id.
                headers["X-Amzn-Trace-Id"] = _new_trace_id(options.trace_id_version)

        request = HttpRequest(
            method=self._method, url=url, headers=headers, body=body, retry_non_idempotent=self._retry_non_idempotent,
            timeout=timeout,
        )

        # 4-6. Send + retry loop
        attempt = 1  # 1-based: the number of the failure being judged by the retry policy
        # Write gate: the loop, not the policy, decides it. No policy retries a write without this request's opt-in.
        retry_allowed = may_retry_method(request)
        already_rejected = False
        while True:
            result = await self._http_client.send(request)

            if result.is_err():
                should, delay = (
                    self._retry_policy.should_retry(request, attempt, None, result.err.cause()) if retry_allowed else (False, 0.0)
                )
                if should:
                    await asyncio.sleep(delay)
                    attempt += 1
                    continue
                return result

            resp = result.ok
            assert resp is not None

            # 6. 401 with bearer auth — refresh once
            if resp.status_code == 401 and self._use_bearer and not already_rejected and self._credential_manager is not None:
                already_rejected = True
                rejected_token = headers.get("Authorization", "")[len("Bearer "):] or None
                await self._credential_manager.on_bearer_rejected(rejected_token)
                token_result = await self._credential_manager.get_valid_token()
                if token_result.is_err():
                    return Result.failure(token_result.err)  # type: ignore[arg-type]
                headers["Authorization"] = f"Bearer {token_result.ok}"
                auth_hash = hashlib.sha256(headers["Authorization"].encode()).hexdigest()
                cache_key = f"{url}|{auth_hash}"
                request = HttpRequest(
                    method=self._method, url=url, headers=headers, body=body,
                    retry_non_idempotent=self._retry_non_idempotent, timeout=timeout,
                )
                attempt += 1
                continue

            # 5. Retry policy on response
            should, delay = self._retry_policy.should_retry(request, attempt, resp, None) if retry_allowed else (False, 0.0)
            if should:
                await asyncio.sleep(delay)
                attempt += 1
                continue

            # 7. Cache store on success GET (never freeze an error into the cache)
            if self._method == "GET" and cache_ttl is not None and 200 <= resp.status_code < 300:
                storable, max_age = _cache_control(resp) if auto_cache else (True, None)
                if max_age is not None:
                    cache_ttl = max_age
                if storable and cache_ttl > 0:
                    await self._cache.set(cache_key, _serialize_response(resp), cache_ttl)
            elif auto_cache and self._method != "GET" and 200 <= resp.status_code < 300:
                # A successful write may have changed anything cached automatically.
                await self._cache.clear()

            return Result.success(resp)
