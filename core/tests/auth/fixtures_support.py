# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Loader and fakes for the shared token validator fixture (testdata/token-validation-fixtures.json)."""

import asyncio
import json
from functools import lru_cache
from pathlib import Path

from accelbyte_sdk.core.auth.jwt_validator import JwksCache, JwtValidator
from accelbyte_sdk.core.auth.permission import Permission
from accelbyte_sdk.core.auth.providers import (
    BloomParams,
    NamespaceContext,
    Providers,
    RevocationList,
    RevokedUser,
)
from accelbyte_sdk.core.types import Result

FIXTURE_PATH = Path(__file__).parent / "testdata" / "token-validation-fixtures.json"


@lru_cache(maxsize=1)
def load() -> dict:
    return json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))


def token(name: str) -> dict:
    for t in load()["tokens"]:
        if t["name"] == name:
            return t
    raise KeyError(name)


def perms(items) -> list[Permission]:
    return [Permission(p["resource"], p["action"]) for p in items]


def new_jwt() -> JwtValidator:
    jwks = load()["jwks"]
    keys = jwks["keys"] if isinstance(jwks, dict) else jwks

    async def fetch():
        return Result.success(list(keys))

    return JwtValidator(JwksCache(fetch))


class FakeEnv:
    """Revocation, role and namespace-context providers answering from a fixture token."""

    def __init__(self, tok: dict) -> None:
        self.tok = tok
        self.state = {"revocation": "ok", "role": "ok", "namespaceContext": "ok"}
        self.rev_calls = 0
        self.role_calls = 0
        self.ctx_calls = 0
        self.gate: asyncio.Event | None = None
        self.role_override = None
        self.last_headers = None

    def set(self, tok: dict, state: dict) -> None:
        self.tok, self.state = tok, state

    async def _wait(self) -> None:
        if self.gate is not None:
            await self.gate.wait()

    # revocation provider (the env itself)
    async def get(self, ctx) -> RevocationList:
        self.rev_calls += 1
        self.last_headers = ctx.additional_headers
        await self._wait()
        if self.state["revocation"] != "ok":
            raise RuntimeError("revocation down")
        rl = self.tok["revocationList"]
        b = rl["bloom"]
        return RevocationList(
            filter=BloomParams(k=b["k"], bits=list(b["bits"]), m=b.get("m")),
            revoked_users=[RevokedUser(u["id"], u["revokedAt"]) for u in rl["revokedUsers"]],
        )

    # role provider
    async def get_role(self, ctx, role_id):
        return await self._role("role", "", role_id)

    async def get_role_override(self, ctx, namespace, role_id):
        return await self._role("override", namespace, role_id)

    async def _role(self, kind, namespace, role_id):
        self.role_calls += 1
        await self._wait()
        if self.role_override is not None:
            return self.role_override()
        if self.state["role"] != "ok":
            raise RuntimeError("role down")
        for r in self.tok["rolePermissions"]:
            if r["kind"] == kind and r["roleId"] == role_id and (kind == "role" or r["namespace"] == namespace):
                return perms(r["permissions"])
        raise LookupError(f"role {namespace}/{role_id} not in fixture")

    def providers(self) -> Providers:
        return Providers(revocation=self, roles=self, namespace_contexts=_NsProvider(self))


class _NsProvider:
    def __init__(self, env: FakeEnv) -> None:
        self.env = env

    async def get(self, ctx, namespace):
        e = self.env
        e.ctx_calls += 1
        await e._wait()
        if e.state["namespaceContext"] != "ok":
            raise RuntimeError("namespace context down")
        for c in e.tok["namespaceContexts"]:
            if c["namespace"] == namespace:
                return NamespaceContext(
                    namespace=c["namespace"],
                    type=c["type"],
                    publisher_namespace=c["publisherNamespace"],
                    studio_namespace=c["studioNamespace"],
                )
        raise LookupError(f"namespace {namespace} not in fixture")
