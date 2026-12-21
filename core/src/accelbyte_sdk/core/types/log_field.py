# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from dataclasses import dataclass


@dataclass
class LogField:
    key: str
    value: object
