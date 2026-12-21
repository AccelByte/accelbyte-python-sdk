# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class BaseTLSConfig:
    """TLS configuration specifying the root certificate file for secure connections."""

    root_cert_file_name: str | None = None
    """Filename of the root certificate used to verify TLS connections."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "BaseTLSConfig":
        return cls(
            root_cert_file_name=d.get("rootCertFileName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.root_cert_file_name is not None:
            out["rootCertFileName"] = self.root_cert_file_name
        return out
