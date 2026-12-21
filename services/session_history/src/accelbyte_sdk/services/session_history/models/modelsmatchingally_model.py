# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsmatchingparty_model import ModelsMatchingParty


@dataclass(kw_only=True)
class ModelsMatchingAlly:
    matching_parties: list[ModelsMatchingParty]

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsMatchingAlly":
        return cls(
            matching_parties=[
                ModelsMatchingParty.from_dict(x)
                for x in d.get("matching_parties") or []
            ],
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.matching_parties is not None:
            out["matching_parties"] = [x.to_dict() for x in self.matching_parties]
        return out
