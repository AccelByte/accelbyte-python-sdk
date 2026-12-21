# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from dataclasses import dataclass, field


@dataclass
class HttpResponse:
    status_code: int
    headers: dict[str, list[str]] = field(default_factory=dict)
    body: bytes = b""
