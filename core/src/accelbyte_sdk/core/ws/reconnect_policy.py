# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Reconnect policy for resilient WebSocket connections (Porting guide section 6a).

``client_default`` (Lobby, Chat): 10 attempts and 60 s in total, with backoff, and stops on
the application close codes 4001-4004. ``server_default`` (DSHub, Watchdog): the same
attempts, total time and backoff, but retries on any close code. Both take the
``ws_reconnect_*`` settings as overrides (Settings-Spec section 6).
"""

from __future__ import annotations

import random
from collections.abc import Callable
from dataclasses import dataclass, field

from accelbyte_sdk.core.types.sdk_options import WebSocketOptions


@dataclass(frozen=True)
class ReconnectPolicy:
    #: Delay before the first attempt, seconds. Doubles per attempt up to ``max_delay``.
    base_delay: float = 1.0
    max_delay: float = 30.0
    #: Attempts before giving up.
    max_attempts: int = 10
    #: Give up once disconnected this long, seconds.
    total_timeout: float = 60.0
    #: Close codes that end the connection for good (per-close-code override).
    stop_on_close_codes: frozenset[int] = field(default_factory=lambda: frozenset({4001, 4002, 4003, 4004}))
    #: Backoff is multiplied by a random factor in [1 - jitter, 1 + jitter].
    jitter: float = 0.25
    #: Seconds disconnected before the massive-outage event fires (once per outage).
    massive_outage_threshold: float = 30.0

    def should_stop(self, close_code: int) -> bool:
        return close_code in self.stop_on_close_codes

    def backoff(self, attempt: int, rng: Callable[[], float] = random.random) -> float:
        """Delay before reconnect attempt ``attempt`` (0-based), with jitter."""
        delay = min(self.max_delay, self.base_delay * (2 ** min(attempt, 30)))
        if self.jitter <= 0:
            return delay
        return delay * (1 + self.jitter * (2 * rng() - 1))


def _overlay(policy: ReconnectPolicy, options: WebSocketOptions | None) -> ReconnectPolicy:
    """Apply the ``ws_*`` settings. The settings defaults equal the policy defaults."""
    if options is None:
        return policy
    return ReconnectPolicy(
        **{
            **policy.__dict__,
            "base_delay": options.backoff_base / 1000,
            "max_delay": options.backoff_cap / 1000,
            "max_attempts": options.reconnect_max,
            "total_timeout": float(options.reconnect_total_timeout),
            "massive_outage_threshold": float(options.massive_outage_threshold),
        }
    )


def client_default(options: WebSocketOptions | None = None) -> ReconnectPolicy:
    return _overlay(ReconnectPolicy(), options)


def server_default(options: WebSocketOptions | None = None) -> ReconnectPolicy:
    return _overlay(ReconnectPolicy(stop_on_close_codes=frozenset()), options)
