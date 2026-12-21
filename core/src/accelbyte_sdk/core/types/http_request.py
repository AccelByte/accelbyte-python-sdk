# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from dataclasses import dataclass, field


@dataclass(repr=False)
class HttpRequest:
    method: str
    url: str
    headers: dict[str, str] = field(default_factory=dict)
    body: bytes | None = None
    # Opt-in for this one request to retrying PUT, DELETE, POST and PATCH (AGS has no idempotency
    # guarantee for writes). The retry loop enforces the gate for every policy.
    retry_non_idempotent: bool = False
    # Total timeout in seconds for this request; None keeps the HTTP client's own default.
    timeout: float | None = None

    def __repr__(self) -> str:
        # Never print the body (file bytes, passwords) or header values (Authorization).
        size = "None" if self.body is None else f"<{len(self.body)} bytes>"
        return (f"HttpRequest(method={self.method!r}, url={self.url!r}, "
                f"headers={sorted(self.headers)!r}, body={size})")
