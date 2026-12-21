# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Data sources of the token validator: protocols and the value types they return.

Providers are async and signal failure by raising. ``ProviderContext.additional_headers``
carries per-call headers (for example trace propagation) that implementations should add
to their requests. Provider calls run detached from any single caller's cancellation and
under ``TokenValidatorOptions.fetch_timeout``.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Protocol

from accelbyte_sdk.core.auth.claims import Permission

# Namespace context types (lowercase; comparison is case-insensitive).
TYPE_PUBLISHER = "publisher"
TYPE_STUDIO = "studio"
TYPE_GAME = "game"


@dataclass(frozen=True)
class NamespaceContext:
    """Where a namespace sits in the publisher/studio/game tree."""

    namespace: str
    type: str  # publisher / studio / game, compared case-insensitively (the backend sends "Publisher", "Studio", "Game")
    publisher_namespace: str = ""
    studio_namespace: str = ""


@dataclass(frozen=True)
class RevokedUser:
    """A user whose tokens issued at or before ``revoked_at`` (epoch seconds) are revoked."""

    id: str
    revoked_at: int


@dataclass(frozen=True)
class BloomParams:
    """Raw revocation filter fields as returned by the backend. ``m`` is None when absent
    (then ``m = len(bits) * 64``). ``bits`` are unsigned 64-bit words."""

    k: int
    bits: Sequence[int]
    m: int | None = None


@dataclass(frozen=True)
class RevocationList:
    """The revoked-token filter plus the revoked users."""

    filter: BloomParams
    revoked_users: Sequence[RevokedUser] = ()


@dataclass(frozen=True)
class ProviderContext:
    additional_headers: Mapping[str, str] | None = None


class RevocationListProvider(Protocol):
    async def get(self, ctx: ProviderContext) -> RevocationList: ...


class RolePermissionProvider(Protocol):
    """``get_role`` is the global role (used for namespace ``"*"``); ``get_role_override`` is
    the role as configured in a namespace (trailing ``-`` already stripped)."""

    async def get_role(self, ctx: ProviderContext, role_id: str) -> Sequence[Permission]: ...

    async def get_role_override(
        self, ctx: ProviderContext, namespace: str, role_id: str
    ) -> Sequence[Permission]: ...


class NamespaceContextProvider(Protocol):
    async def get(self, ctx: ProviderContext, namespace: str) -> NamespaceContext | None: ...


@dataclass
class Providers:
    """Data sources of a TokenValidator. ``revocation`` is always required; ``roles`` and
    ``namespace_contexts`` only when a permission is requested."""

    revocation: RevocationListProvider | None = None
    roles: RolePermissionProvider | None = None
    namespace_contexts: NamespaceContextProvider | None = None
