# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Permission matching (port of Go SDK v0.87.1 validatePermissions, stricter action rule)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from accelbyte_sdk.core.auth.claims import Permission
from accelbyte_sdk.core.auth.providers import TYPE_GAME, NamespaceContext

__all__ = ["Permission", "replace_resource", "match_permissions"]


def replace_resource(resource: str, namespace: str, user_id: str) -> str:
    """Substitute ``{namespace}`` and ``{userId}``; an empty value leaves the placeholder."""
    if namespace:
        resource = resource.replace("{namespace}", namespace)
    if user_id:
        resource = resource.replace("{userId}", user_id)
    return resource


def _action_granted(granted: int, wanted: int) -> bool:
    return wanted != 0 and granted & wanted == wanted


def match_permissions(
    perms: Sequence[Permission],
    resource: str,
    action: int,
    ctxs: Mapping[str, NamespaceContext],
) -> bool:
    """True if any granted permission covers ``resource`` with ``action``.

    The action must be fully granted (``(granted & wanted) == wanted``, ``wanted != 0``),
    also for a lone ``*`` resource. ``ctxs`` maps a namespace to its context for the
    ``studio-`` prefix rule.
    """
    required = resource.split(":")
    for p in perms:
        has = p.resource.split(":")
        hl, rl = len(has), len(required)
        matches = True
        for i in range(min(hl, rl)):
            s1, s2 = has[i], required[i]
            if s1 == s2 or s1 == "*":
                continue
            if s1.endswith("-") and i > 0 and has[i - 1] == "NAMESPACE":
                if "-" in s2 and len(s2.split("-")) == 2 and s2.startswith(s1):
                    continue
                if s1 == s2 + "-":
                    continue
                c = ctxs.get(s2)
                if c is not None and c.type.lower() == TYPE_GAME and c.studio_namespace != "" and s1.startswith(c.studio_namespace):
                    continue
            matches = False
            break
        if not matches:
            continue
        if hl < rl:
            if has[hl - 1] != "*":
                continue
            if hl < 2:
                if _action_granted(p.action, action):
                    return True
                continue
            if has[hl - 2] in ("NAMESPACE", "USER"):
                continue
        elif hl > rl:
            if any(has[i] != "*" for i in range(rl, hl)):
                continue
        if _action_granted(p.action, action):
            return True
    return False
