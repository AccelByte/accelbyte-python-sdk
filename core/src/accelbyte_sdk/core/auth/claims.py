# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Access token claims and a never-raising payload parser (signature is not checked here)."""

from __future__ import annotations

import base64
import binascii
import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import Result

# Action bits of Permission.action.
ACTION_CREATE = 1
ACTION_READ = 2
ACTION_UPDATE = 4
ACTION_DELETE = 8


@dataclass(frozen=True)
class Permission:
    """A resource pattern with an action bitmask."""

    resource: str
    action: int


@dataclass(frozen=True)
class NamespaceRole:
    """A role granted in a namespace (``"*"`` = all namespaces)."""

    role_id: str
    namespace: str


@dataclass
class Claims:
    """Decoded access token payload (absent claims are empty/zero)."""

    namespace: str = ""
    parent_namespace: str = ""
    subject: str = ""
    jti: str = ""
    issued_at: int = 0
    expires_at: int = 0
    roles: list[str] = field(default_factory=list)
    permissions: list[Permission] = field(default_factory=list)
    namespace_roles: list[NamespaceRole] = field(default_factory=list)
    extend_namespace: str = ""
    scope: str = ""
    client_id: str = ""
    issuer: str = ""
    audience: list[str] = field(default_factory=list)
    #: Whether the payload carries a ``permissions`` key at all (JSON null counts). IAM omits it
    #: on refresh and ID tokens; access tokens always have it.
    has_permissions_claim: bool = False


def _get(obj: Mapping[str, Any], name: str) -> Any:
    """Field lookup: exact key first, then case-insensitive (as Go's encoding/json does)."""
    if name in obj:
        return obj[name]
    low = name.lower()
    for k, v in obj.items():
        if isinstance(k, str) and k.lower() == low:
            return v
    return None


def _str(obj: Mapping[str, Any], name: str) -> str:
    v = _get(obj, name)
    if v is None:
        return ""
    if not isinstance(v, str):
        raise ValueError(f"claim {name!r} is not a string")
    return v


def _int(obj: Mapping[str, Any], name: str, allow_float: bool) -> int:
    v = _get(obj, name)
    if v is None:
        return 0
    if isinstance(v, bool) or not isinstance(v, (int, float)) or (not allow_float and not isinstance(v, int)):
        raise ValueError(f"claim {name!r} is not a number")
    try:
        out = int(v)
    except (OverflowError, ValueError) as e:
        raise ValueError(f"claim {name!r} is out of range") from e
    if not -(2**63) <= out <= 2**63 - 1:
        raise ValueError(f"claim {name!r} is out of int64 range")
    return out


def _list(obj: Mapping[str, Any], name: str) -> list[Any]:
    v = _get(obj, name)
    if v is None:
        return []
    if not isinstance(v, list):
        raise ValueError(f"claim {name!r} is not an array")
    return v


def _str_list(obj: Mapping[str, Any], name: str) -> list[str]:
    items = _list(obj, name)
    if not all(isinstance(i, str) for i in items):
        raise ValueError(f"claim {name!r} is not an array of strings")
    return list(items)


def _obj_list(obj: Mapping[str, Any], name: str) -> list[Mapping[str, Any]]:
    out = []
    for i in _list(obj, name):
        if i is None:
            i = {}
        if not isinstance(i, dict):
            raise ValueError(f"claim {name!r} has a non-object entry")
        out.append(i)
    return out


def claims_from_payload(payload: Any) -> Claims:
    """Build ``Claims`` from a decoded JSON payload. Raises ``ValueError`` on a non-object
    payload or a wrongly typed claim."""
    if not isinstance(payload, dict):
        raise ValueError("access token: payload is not a JSON object")
    aud = _get(payload, "aud")
    if aud is None:
        audience: list[str] = []
    elif isinstance(aud, str):
        audience = [aud]
    elif isinstance(aud, list) and all(isinstance(a, str) for a in aud):
        audience = list(aud)
    else:
        raise ValueError("claim 'aud' is neither a string nor an array of strings")
    return Claims(
        namespace=_str(payload, "namespace"),
        parent_namespace=_str(payload, "parent_namespace"),
        subject=_str(payload, "sub"),
        jti=_str(payload, "jti"),
        issued_at=_int(payload, "iat", True),
        expires_at=_int(payload, "exp", True),
        roles=_str_list(payload, "roles"),
        permissions=[
            Permission(_str(p, "Resource"), _int(p, "Action", False)) for p in _obj_list(payload, "permissions")
        ],
        namespace_roles=[
            NamespaceRole(_str(r, "roleId"), _str(r, "namespace")) for r in _obj_list(payload, "namespace_roles")
        ],
        extend_namespace=_str(payload, "extend_namespace"),
        scope=_str(payload, "scope"),
        client_id=_str(payload, "client_id"),
        issuer=_str(payload, "iss"),
        audience=audience,
        has_permissions_claim="permissions" in payload,
    )


def _parse_failure(message: str, cause: Exception | None = None) -> Result[Claims]:
    return Result.failure(ErrorContext(ErrorKind.PARSE_ERROR, message, cause=cause))


def parse_access_token(token: str) -> Result[Claims]:
    """Decode the payload of a JWT without verifying the signature. Never raises."""
    if not isinstance(token, str):
        return _parse_failure("access token: not a string")
    parts = token.split(".")
    if len(parts) != 3:
        return _parse_failure("access token: expected 3 dot-separated parts")
    try:
        b64 = parts[1].rstrip("=")
        payload = json.loads(base64.b64decode(b64 + "=" * (-len(b64) % 4), altchars=b"-_", validate=True))
        return Result.success(claims_from_payload(payload))
    except (ValueError, TypeError, binascii.Error, RecursionError) as e:
        return _parse_failure(f"access token: {e}", e)
