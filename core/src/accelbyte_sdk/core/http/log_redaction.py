# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Redaction of HTTP and WebSocket traffic before a logger sees it.

Settings-Spec section 5, "Body logging and redaction". Stdlib only. The caller redacts first
and builds log text only from the result; a Debugger never receives a raw header, URL or body.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from urllib.parse import unquote_plus, urlsplit, urlunsplit

REDACTED = "***"
BEARER_REDACTED = "Bearer ***"
BASIC_REDACTED = "Basic ***"

#: At most this many bytes of a body are logged; the rest is replaced by a truncation marker.
BODY_LIMIT = 4096

#: Built-in body keys (compared with ``_key_norm``). ``log_redact_keys`` adds to this list.
DEFAULT_BODY_REDACT_KEYS: tuple[str, ...] = (
    # Credentials
    "password", "newPassword", "clientSecret", "accessToken", "refreshToken", "idToken",
    "token", "code", "codeVerifier", "secret", "apiKey", "privateKey", "otp", "mfaCode",
    "ticket", "loginQueueTicket", "linkingToken", "mfaToken",
    # Personal data
    "email", "emailAddress", "phoneNumber", "dateOfBirth", "birthDate", "address",
    "userName", "displayName", "uniqueDisplayName", "ip", "ipAddress", "deviceId",
)

#: Query parameters whose value is replaced by ``***`` in a logged URL.
SENSITIVE_QUERY_PARAMS = frozenset({
    "access_token", "refresh_token", "id_token", "token", "code", "code_verifier",
    "client_secret", "password", "api_key", "signature",
})

_SENSITIVE_HEADERS = frozenset({
    "proxy-authorization", "cookie", "set-cookie", "x-api-key", "x-auth-token",
})

# Bodies of these endpoints are never logged, only their byte count.
_NO_BODY_PATH_MARKERS = ("/oauth/", "/logout")
_JSON_TYPE = "application/json"
_FORM_TYPE = "application/x-www-form-urlencoded"

_QUERY_SECRET_IN_TEXT = re.compile(
    r"(?i)\b(" + "|".join(sorted(SENSITIVE_QUERY_PARAMS)) + r")=[^&\s'\")#]*"
)


def _key_norm(key: str) -> str:
    """Case-insensitive, ignoring ``_`` and ``-``: ``client_secret`` == ``clientSecret``."""
    return key.replace("_", "").replace("-", "").lower()


def _media_type(content_type: str | None) -> str:
    if not content_type:
        return ""
    return content_type.split(";", 1)[0].strip().lower()


def _is_json(media: str) -> bool:
    return media == _JSON_TYPE or media.endswith("+json")


def _url_path(url: str) -> str:
    try:
        return urlsplit(url).path.lower()
    except ValueError:
        return url.lower()


def _redact_query_pair(pair: str) -> str:
    name, _, _ = pair.partition("=")
    if unquote_plus(name).lower() in SENSITIVE_QUERY_PARAMS:
        return f"{name}={REDACTED}"
    return pair


def _cap(rendered: str, total: int) -> str:
    """Keep at most ``BODY_LIMIT`` bytes of ``rendered``; ``total`` is the original body size."""
    data = rendered.encode("utf-8")
    if len(data) <= BODY_LIMIT:
        return rendered
    head = data[:BODY_LIMIT].decode("utf-8", errors="ignore")
    return f"{head}...(truncated, {total} bytes)"


class LogRedactor:
    """Redacts headers, URLs, bodies and free text for trace logging.

    ``extra_keys`` are added to the built-in body key list (``log_redact_keys``); the built-in
    list cannot be reduced.
    """

    def __init__(self, extra_keys: Iterable[str] = ()) -> None:
        keys = (*DEFAULT_BODY_REDACT_KEYS, *(k.strip() for k in extra_keys if k and k.strip()))
        self._body_keys = frozenset(_key_norm(k) for k in keys)

    # ── Headers ──────────────────────────────────────────────────────────────

    def header(self, name: str, value: str) -> str:
        lowered = name.lower()
        if lowered == "authorization":
            parts = str(value).strip().split(None, 1)
            scheme = parts[0].lower() if parts else ""
            if scheme == "bearer":
                return BEARER_REDACTED
            if scheme == "basic":
                return BASIC_REDACTED
            return REDACTED
        if lowered in _SENSITIVE_HEADERS:
            return REDACTED
        return str(value)

    def request_headers(self, headers: Mapping[str, str]) -> list[tuple[str, str]]:
        return [(k, self.header(k, v)) for k, v in headers.items()]

    def response_headers(self, headers: Mapping[str, list[str]]) -> str:
        return ", ".join(f"{k}={self.header(k, ','.join(v))}" for k, v in headers.items())

    # ── URLs and free text ───────────────────────────────────────────────────

    def url(self, url: str) -> str:
        """Query secrets become ``***``, userinfo is masked, the fragment is dropped."""
        try:
            parts = urlsplit(url)
        except ValueError:
            return self.text(url)
        netloc = parts.netloc
        if "@" in netloc:
            netloc = f"{REDACTED}@{netloc.rsplit('@', 1)[1]}"
        query = ""
        if parts.query:
            query = "&".join(_redact_query_pair(p) for p in parts.query.split("&"))
        return urlunsplit((parts.scheme, netloc, parts.path, query, ""))

    def text(self, text: str) -> str:
        """Masks ``name=value`` pairs of sensitive query parameters inside free text."""
        return _QUERY_SECRET_IN_TEXT.sub(lambda m: f"{m.group(1)}={REDACTED}", text)

    def message(self, text: str, url: str | None = None) -> str:
        """Error text: the raw request URL is replaced by its redacted form, then ``text()``."""
        if url:
            text = text.replace(url, self.url(url))
        return self.text(text)

    # ── Bodies ───────────────────────────────────────────────────────────────

    def body(self, body: bytes | str | None, *, url: str, content_type: str | None) -> str:
        """Log text for an HTTP body. The caller gates on body logging and the Trace level."""
        if not body:
            return ""
        raw = body.encode("utf-8") if isinstance(body, str) else bytes(body)
        size = len(raw)
        if any(marker in _url_path(url) for marker in _NO_BODY_PATH_MARKERS):
            return f"<{size} bytes>"
        media = _media_type(content_type)
        if _is_json(media):
            render = self._render_json
        elif media == _FORM_TYPE:
            render = self._render_form
        else:
            return f"<{size} bytes, {media or 'none'}>"
        try:
            rendered = render(raw.decode("utf-8"))
        except Exception:  # noqa: BLE001 - fail safe: an unredacted body is never logged
            return f"<{size} bytes, unparsed>"
        return _cap(rendered, size)

    def payload(self, payload: str | bytes) -> str:
        """Log text for a WebSocket text payload: JSON redaction and the size cap.

        A payload that is not JSON cannot be redacted, so it is logged as ``unparsed``.
        """
        try:
            raw = payload.encode("utf-8", "surrogatepass") if isinstance(payload, str) else bytes(payload)
            size = len(raw)
            rendered = self._render_json(raw.decode("utf-8"))
        except Exception:  # noqa: BLE001 - fail safe
            size = len(payload.encode("utf-8", "surrogatepass")) if isinstance(payload, str) else len(payload)
            return f"<{size} bytes, unparsed>"
        return _cap(rendered, size)

    def _masked(self, key: object) -> bool:
        return _key_norm(str(key)) in self._body_keys

    def _walk(self, node: object) -> object:
        if isinstance(node, dict):
            return {k: (REDACTED if self._masked(k) else self._walk(v)) for k, v in node.items()}
        if isinstance(node, list):
            return [self._walk(v) for v in node]
        return node

    def _render_json(self, text: str) -> str:
        # ensure_ascii keeps the output pure ASCII, so byte and character counts agree.
        return json.dumps(self._walk(json.loads(text)))

    def _render_form(self, text: str) -> str:
        parts = []
        for part in text.split("&"):
            name, sep, _ = part.partition("=")
            if sep and self._masked(unquote_plus(name)):
                parts.append(f"{name}={REDACTED}")
            elif not sep and part and self._masked(unquote_plus(part)):
                parts.append(f"{part}={REDACTED}")
            else:
                parts.append(part)
        return "&".join(parts)
