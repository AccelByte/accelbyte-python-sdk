# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TLSConfig:
    """TLS configuration for secure connections, including the root certificate."""

    root_cert_file_bytes: list[str] | None = None
    """Base64-encoded bytes of the root certificate file."""
    root_cert_file_name: str | None = None
    """File name of the root certificate."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "TLSConfig":
        return cls(
            root_cert_file_bytes=d.get("rootCertFileBytes", []),
            root_cert_file_name=d.get("rootCertFileName"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.root_cert_file_bytes is not None:
            out["rootCertFileBytes"] = self.root_cert_file_bytes
        if self.root_cert_file_name is not None:
            out["rootCertFileName"] = self.root_cert_file_name
        return out
